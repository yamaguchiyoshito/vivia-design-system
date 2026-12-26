"""Resolve design scope from local, versioned sources. No URLs are fetched."""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.29.0"
BASELINE = "vivia-v0.4.18"
FIG_VERSION = "fig-design-system@0.1.0"
MAX_INPUT_BYTES = 256 * 1024


class DesignError(ValueError):
    """Input, local reference or integrity failure."""


@dataclass(frozen=True)
class Issue:
    code: str
    path: str
    message: str

    def to_dict(self) -> dict[str, str]:
        return asdict(self)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _mapping(pairs: list[tuple[str, Any]]) -> dict:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if not isinstance(key, str) or key in result:
            raise DesignError(f"VD-PARSE-001: Duplicate or non-string key: {key!r}")
        result[key] = value
    return result


class _Loader(yaml.SafeLoader):
    pass


def _yaml_mapping(loader: _Loader, node: yaml.MappingNode, deep: bool = False) -> dict:
    pairs = []
    for key, value in node.value:
        if key.tag == "tag:yaml.org,2002:merge":
            raise DesignError("VD-PARSE-001: YAML merge keys are not supported.")
        pairs.append((loader.construct_object(key, deep=deep), loader.construct_object(value, deep=deep)))
    return _mapping(pairs)


_Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _yaml_mapping)


def _walk(value: Any, depth: int = 0) -> None:
    if depth > 32:
        raise DesignError("VD-PARSE-001: Input nesting exceeds 32 levels.")
    if isinstance(value, float) and not math.isfinite(value):
        raise DesignError("VD-PARSE-001: Non-finite numbers are forbidden.")
    if isinstance(value, str) and any(ord(c) < 32 and c not in "\n\r\t" for c in value):
        raise DesignError("VD-PARSE-001: Control characters are forbidden.")
    if isinstance(value, dict):
        for key, child in value.items():
            _walk(key, depth + 1)
            _walk(child, depth + 1)
    elif isinstance(value, list):
        for child in value:
            _walk(child, depth + 1)


def load_brief(path: str | Path) -> dict:
    path = Path(path)
    try:
        if path.stat().st_size > MAX_INPUT_BYTES:
            raise DesignError("VD-PARSE-001: Brief exceeds the 256 KiB limit.")
        raw = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".json":
            value = json.loads(raw, object_pairs_hook=_mapping)
        elif path.suffix.lower() in {".yaml", ".yml"}:
            if any(isinstance(event, yaml.AliasEvent) for event in yaml.parse(raw)):
                raise DesignError("VD-PARSE-001: YAML aliases are not supported.")
            value = yaml.load(raw, Loader=_Loader)
        else:
            raise DesignError("VD-PARSE-001: Use JSON or YAML.")
        _walk(value)
        if not isinstance(value, dict):
            raise DesignError("VD-PARSE-001: Brief root must be an object.")
        return value
    except (OSError, UnicodeError, json.JSONDecodeError, yaml.YAMLError, RecursionError) as exc:
        raise DesignError(f"VD-PARSE-001: Cannot read {path.name}: {exc}") from exc


def read_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_mapping)
        if not isinstance(data, dict):
            raise DesignError(f"VD-REF-001: {path.name} must contain an object.")
        return data
    except (OSError, ValueError) as exc:
        raise DesignError(f"VD-REF-001: Cannot read local reference {path}: {exc}") from exc


def local_file(root: Path, value: str) -> Path:
    """Reject absolute paths, traversal and symlinks outside the reference root."""
    relative = Path(value)
    root = root.resolve()
    target = (root / relative).resolve()
    if relative.is_absolute() or ".." in relative.parts or not target.is_relative_to(root):
        raise DesignError(f"VD-REF-001: Reference must stay inside the distribution: {value}")
    if not target.is_file():
        raise DesignError(f"VD-REF-001: Missing local reference: {value}")
    return target


def registry_issues(root: Path = ROOT) -> list[Issue]:
    issues: list[Issue] = []
    try:
        registry = read_json(root / "assets/registry.json")
    except DesignError as exc:
        return [Issue("VD-ASSET-001", "assets/registry.json", str(exc))]
    if registry.get("version") != VERSION or registry.get("baseline") != BASELINE:
        issues.append(Issue("VD-VERSION-001", "assets/registry.json", "Asset registry version/baseline differs."))
    assets = registry.get("assets")
    if not isinstance(assets, list) or not assets:
        return issues + [Issue("VD-ASSET-001", "assets/registry.json", "Non-empty assets list required.")]
    seen: set[str] = set()
    for entry in assets:
        if not isinstance(entry, dict):
            issues.append(Issue("VD-ASSET-001", "assets/registry.json", "Asset entry must be an object."))
            continue
        asset_id = entry.get("id")
        if not isinstance(asset_id, str) or not asset_id or asset_id in seen:
            issues.append(Issue("VD-ASSET-001", "assets/registry.json", "Asset IDs must be unique non-empty strings."))
        seen.add(str(asset_id))
        if entry.get("status") != "approved":
            continue
        try:
            asset = local_file(root, str(entry.get("path", "")))
            if sha256(asset) != entry.get("sha256"):
                issues.append(Issue("VD-HASH-001", entry.get("path", ""), "Approved asset bytes differ from the registry."))
        except DesignError as exc:
            issues.append(Issue("VD-ASSET-001", str(entry.get("path", "")), str(exc)))
    return issues


def fig_integrity_issues(root: Path = ROOT) -> list[Issue]:
    issues: list[Issue] = []
    try:
        lock = read_json(root / "integrations/fig/lock.json")
        if lock.get("version") != "0.1.0" or lock.get("commit") != "4e80e765613ddaa6005403cdc00380adda0b7415":
            issues.append(Issue("VD-FIG-001", "integrations/fig/lock.json", "Pinned FIG version or commit differs."))
        records = lock.get("files", [])
        if not records:
            issues.append(Issue("VD-FIG-001", "integrations/fig/lock.json", "Pinned FIG file inventory is empty."))
        for record in records:
            rel = f"integrations/fig/vendor/{record['path']}"
            try:
                path = local_file(root, rel)
                if sha256(path) != record.get("sha256"):
                    issues.append(Issue("VD-HASH-001", rel, "Vendored FIG bytes differ from lock."))
            except DesignError as exc:
                issues.append(Issue("VD-FIG-001", rel, str(exc)))
    except (DesignError, KeyError, TypeError) as exc:
        issues.append(Issue("VD-FIG-001", "integrations/fig/lock.json", str(exc)))
    return issues


def _has_figure(brief: dict) -> bool:
    return brief.get("artifact") == "figure" or brief.get("contains_figure", False)


def _identity(brief: dict) -> dict:
    return brief.get("identity", {"symbol": "A01", "purpose": "identification"})


def _figure_profile(brief: dict) -> str:
    return brief.get("figure_profile", {"projection": "presentation", "chat": "inline-chat", "print": "editorial"}.get(brief["delivery"], "default"))


def required_references(brief: dict, root: Path = ROOT) -> list[str]:
    routing = read_json(root / "schema/routing.json")
    paths = routing["base_rules"] + [f"brands/{brief['brand']}.md"]
    paths += routing["artifacts"][brief["artifact"]]["rules"]
    paths += [f"recipes/{brief['intent']}.md", "tokens/design-tokens.json", "assets/registry.json"]
    if _has_figure(brief):
        paths += ["integrations/fig/README.md", "integrations/fig/lock.json"]
        paths += [f"integrations/fig/vendor/spec/{name}.md" for name in
                  ["semantic-grammar", "visual-grammar", "epistemic-grammar", "conformance"]]
        paths += ["integrations/fig/vendor/schema/fig.schema.json"]
        paths += [f"integrations/fig/vendor/profiles/{_figure_profile(brief)}.md", "integrations/fig/vendor/tokens/design-tokens.json"]
    return list(dict.fromkeys(paths))


def validate_brief(brief: Any, root: Path = ROOT, *, integrity: bool = True) -> list[Issue]:
    issues: list[Issue] = []
    try:
        _walk(brief)
        schema = read_json(root / "schema/brief.schema.json")
        routing = read_json(root / "schema/routing.json")
    except DesignError as exc:
        return [Issue("VD-PARSE-001", "$", str(exc))]
    for error in sorted(Draft202012Validator(schema).iter_errors(brief), key=lambda e: str(list(e.absolute_path))):
        location = "$" + "".join(f"[{v}]" if isinstance(v, int) else f".{v}" for v in error.absolute_path)
        issues.append(Issue("VD-SCHEMA-001", location, error.message))
    if issues:
        return issues
    for name in ["title", "audience", "goal"]:
        if not brief[name].strip():
            issues.append(Issue("VD-SCHEMA-001", f"$.{name}", "Whitespace-only content is not a design brief."))
    artifact = routing["artifacts"][brief["artifact"]]
    if brief["delivery"] not in artifact["deliveries"]:
        issues.append(Issue("VD-DELIVERY-001", "$.delivery", f"{brief['artifact']} does not support {brief['delivery']} in v{VERSION}."))
    allowed_formats = set(artifact["formats"]) & set(routing["delivery_formats"][brief["delivery"]])
    for output in brief.get("outputs", []):
        if output not in allowed_formats:
            issues.append(Issue("VD-FORMAT-001", "$.outputs", f"{output} is not an available output for this artifact/delivery pair."))
    if not _has_figure(brief) and any(key in brief for key in ["figure_spec", "figure_profile"]):
        issues.append(Issue("VD-FIG-001", "$.contains_figure", "Figure configuration requires artifact=figure or contains_figure=true."))
    identity = _identity(brief)
    symbol, purpose = identity["symbol"], identity["purpose"]
    expected = {"A01": "identification", "B01-R1": "concept", "none": "none"}
    if purpose != expected[symbol]:
        issues.append(Issue("VD-IDENTITY-001", "$.identity", "A01 identifies; B01-R1 expresses the concept; none has no identity role."))
    if symbol == "B01-R1" and (brief["brand"] != "vivia" or brief["artifact"] not in {"website", "brand-asset", "slides"}):
        issues.append(Issue("VD-IDENTITY-001", "$.identity", "B01-R1 is limited to vivia concept surfaces, covers and concept slides."))
    if integrity:
        issues += registry_issues(root)
        if _has_figure(brief):
            issues += fig_integrity_issues(root)
        try:
            tokens = read_json(root / "tokens/design-tokens.json")
            if tokens.get("version") != VERSION or tokens.get("brand_baseline") != BASELINE:
                issues.append(Issue("VD-VERSION-001", "tokens/design-tokens.json", "Token version/baseline differs."))
            for relative in required_references(brief, root):
                try:
                    local_file(root, relative)
                except DesignError as exc:
                    issues.append(Issue("VD-REF-001", relative, str(exc)))
        except (DesignError, KeyError) as exc:
            issues.append(Issue("VD-REF-001", "$", str(exc)))
    return issues


def resolve_tokens(brand: str, root: Path = ROOT) -> dict:
    tokens = read_json(root / "tokens/design-tokens.json")
    source = dict(tokens["primitives"]["brands"][brand])
    source.setdefault("bg", source["base"])
    source["accent"] = tokens["primitives"]["surface_accents"][brand]
    roles = {namespace: {key: source[value.removeprefix("$brand.")] if value.startswith("$brand.") else value
                         for key, value in entries.items()}
             for namespace, entries in tokens["roles"].items()}
    return {"brand": brand, "primitives": source, "roles": roles, "spacing": tokens["spacing"],
            "typography": tokens["typography"], "geometry": tokens["geometry"],
            "motion": tokens["motion"], "identity": tokens["identity"], "systems": tokens["systems"]}


def resolve_brief(brief: dict, root: Path = ROOT) -> dict:
    issues = validate_brief(brief, root)
    if issues:
        raise DesignError("\n".join(f"{v.code} {v.path}: {v.message}" for v in issues))
    routing = read_json(root / "schema/routing.json")
    tokens = resolve_tokens(brief["brand"], root)
    references = [{"path": path, "sha256": sha256(local_file(root, path)), "required": True}
                  for path in required_references(brief, root)]
    registry = read_json(root / "assets/registry.json")
    identity = _identity(brief)
    assets = [entry for entry in registry["assets"]
              if entry.get("symbol") == identity["symbol"] and entry.get("status") == "approved"]
    if identity["symbol"] != "none" and not assets:
        raise DesignError(f"VD-ASSET-001: No approved {identity['symbol']} original in the registry.")
    requested_motion = brief.get("motion", "reduced")
    effective_motion = "static" if brief["delivery"] in {"print", "chat"} else requested_motion
    artifact = routing["artifacts"][brief["artifact"]]
    formats = sorted(set(artifact["formats"]) & set(routing["delivery_formats"][brief["delivery"]]))
    checks = ["内容と主張の根拠を原資料と照合する", "ブランド・成果物・出力先を別々に確認する",
              "ロゴは原本を参照し形状を変更しない", "実際の出力を確認し未検証項目を記録する"]
    checks += artifact["review"] + routing["delivery_conditions"][brief["delivery"]]
    result = {
        "version": VERSION, "brand_baseline": BASELINE, "brief": brief,
        "reference_root": str(root.resolve()),
        "references": references, "assets": assets, "tokens": tokens,
        "identity": identity,
        "motion": {"requested": requested_motion, "effective": effective_motion,
                   "identity_final_state": effective_motion != "standard",
                   "rule": "停止・軽減・静止出力では情報と操作を保つ。ブランド演出で入力応答を待たせない。"},
        "available_formats": formats, "selected_formats": brief.get("outputs", formats),
        "work": ["目的と対象読者を制作ブリーフに固定する", "必須参照と原本資産を読む",
                 "媒体の編集可能なソースから制作する", "内容・ブランド・媒体・操作・成果物を確認する"],
        "review_checklist": list(dict.fromkeys(checks)),
        "unsupported_automation": routing["unsupported_automation"],
        "verification_scope": "This resolver verifies local structure, references and hashes; it does not certify factual truth or visual quality.",
    }
    if _has_figure(brief):
        profile = _figure_profile(brief)
        result["figure"] = {
            "spec": FIG_VERSION, "profile": profile,
            "cli": "integrations/fig/vendor/scripts/fig.py",
            "lock": "integrations/fig/lock.json", "embedding_surface": "#FFFFFF",
            "policy": "FIG semantic roles, relations and evidence states are preserved. Brand colors are not silently injected into existing FIG profiles.",
            "automatic_svg_patterns": ["structure", "causality", "dependency", "network", "hierarchy", "cycle", "transformation"],
            "table_only_patterns": ["timeline", "comparison", "matrix"],
        }
    return result


def contrast_ratio(foreground: str, background: str) -> float:
    def lum(color: str) -> float:
        values = [int(color.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in values]
        return sum(weight * value for weight, value in zip((.2126, .7152, .0722), linear))
    a, b = sorted((lum(foreground), lum(background)))
    return (b + .05) / (a + .05)


def contrast_report(root: Path = ROOT) -> list[dict]:
    report = []
    for brand in read_json(root / "tokens/design-tokens.json")["primitives"]["brands"]:
        ui = resolve_tokens(brand, root)["roles"]["ui"]
        pairs = [("text.primary", "surface.background", 4.5), ("text.secondary", "surface.background", 4.5),
                 ("text.primary", "surface.panel", 4.5), ("text.secondary", "surface.panel", 4.5),
                 ("action.on_primary", "action.primary", 4.5), ("border.control", "surface.background", 3),
                 ("focus.ring", "surface.background", 3), ("focus.ring", "surface.panel", 3)]
        for foreground, background, minimum in pairs:
            ratio = contrast_ratio(ui[foreground], ui[background])
            report.append({"brand": brand, "foreground": foreground, "background": background,
                           "ratio": round(ratio, 3), "minimum": minimum, "pass": ratio >= minimum})
    return report


def generate_css(root: Path = ROOT) -> str:
    source = read_json(root / "tokens/design-tokens.json")
    parts = ["/* Generated from tokens/design-tokens.json. Do not edit. */"]
    for brand in source["primitives"]["brands"]:
        tokens = resolve_tokens(brand, root)
        ui = tokens["roles"]["ui"]
        selector = (":root, " if brand == "vivia" else "") + f'[data-brand="{brand}"]'
        aliases = {"bg": "surface.background", "text": "text.primary", "muted": "text.secondary",
                   "border": "border.decorative", "control-border": "border.control", "focus": "focus.ring",
                   "primary": "action.primary", "on-primary": "action.on_primary", "panel": "surface.panel"}
        values = {f"--vds-color-{key}": ui[role] for key, role in aliases.items()}
        values["--vds-color-accent"] = tokens["primitives"]["accent"]
        values["--vds-brand-base"] = tokens["primitives"]["base"]
        values.update({f"--vds-space-{key}": f"{value['value']}{value['unit']}" for key, value in source["spacing"].items()})
        values.update({f"--vds-font-{kind}": source["typography"][f"font_{kind}"] for kind in ["body", "display", "mono"]})
        values["--vds-radius-control"] = f"{source['geometry']['control_radius_px']}px"
        values["--vds-measure-text"] = f"{source['typography']['browser']['measure']['value']}px"
        values["--vds-content-max"] = f"{source['geometry']['content_max_px']}px"
        values["--vds-motion-response"] = f"{source['motion']['interface']['responseMs']}ms"
        values["color-scheme"] = "dark" if brand in {"vivia", "studio"} else "light"
        parts.append(selector + " {\n" + "\n".join(f"  {key}: {value};" for key, value in values.items()) + "\n}")
    # Independent system namespaces; retain legacy aliases for existing artifacts.
    def flatten(prefix, node):
        for key, value in node.items():
            name = prefix + "-" + key
            if isinstance(value, dict):
                yield from flatten(name, value)
            else:
                yield name, value
    parts.append(":root {\n" + "\n".join(f"  {key}: {value};" for key, value in flatten("--vds", source["systems"])) + "\n}")
    parts += ['[data-system="interface"] { --vds-radius-control: var(--vds-interface-radius-input); }',
              '[data-system="editorial"] { --vds-radius-control: var(--vds-editorial-radius-control); }']
    parts += ["[data-motion=\"static\"], [data-motion=\"reduced\"] { --vds-motion-response: 0ms; }",
              "@media (prefers-reduced-motion: reduce) { :root, [data-brand] { --vds-motion-response: 0ms; } }",
              ".vds-figure { background: #FFFFFF; color: #24332C; overflow: auto; }",
              "@media print { :root, [data-brand] { --vds-motion-response: 0ms; } }"]
    return "\n\n".join(parts) + "\n"

