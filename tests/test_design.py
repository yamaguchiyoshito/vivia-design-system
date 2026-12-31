"""Behavioral checks for scope, portable input and immutable design dependencies."""

from __future__ import annotations

import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from designlib.core import (BASELINE, VERSION, DesignError, contrast_report, fig_integrity_issues,
                            generate_css, load_brief, local_file, read_json, registry_issues,
                            resolve_brief, resolve_tokens, sha256, validate_brief)

BRIEF = {"version": VERSION, "brand_baseline": BASELINE, "brand": "atlas", "artifact": "ui",
         "delivery": "browser", "intent": "connect", "title": "断片をつなぐ", "audience": "編集者",
         "goal": "関係を選び、内容を失わずに表現を組み立てる"}


def brief(**changes: object) -> dict:
    return dict(copy.deepcopy(BRIEF), **changes)


class ScopeTests(unittest.TestCase):
    def test_artifact_delivery_contract(self):
        allowed = {"website": {"browser"}, "ui": {"browser"},
                   "article": {"browser", "chat", "print"}, "document": {"browser", "chat", "print"},
                   "slides": {"browser", "projection", "print"}, "brand-asset": {"browser", "print"},
                   "figure": {"browser", "chat", "projection", "print"}}
        for artifact, deliveries in allowed.items():
            for delivery in {"browser", "chat", "projection", "print"}:
                with self.subTest(artifact=artifact, delivery=delivery):
                    codes = {issue.code for issue in validate_brief(brief(artifact=artifact, delivery=delivery), integrity=False)}
                    self.assertEqual("VD-DELIVERY-001" in codes, delivery not in deliveries)

    def test_versions_unknown_fields_and_empty_content_fail(self):
        for changes in [{"version": "0.5.0"}, {"brand_baseline": "vivia-v0.4.17"}, {"brand": "custom"},
                        {"theme": "red"}, {"title": "  "}, {"motion": "slow"}]:
            with self.subTest(changes=changes):
                self.assertIn("VD-SCHEMA-001", {issue.code for issue in validate_brief(brief(**changes), integrity=False)})

    def test_scope_uses_only_selected_brand_artifact_and_intent(self):
        resolved = resolve_brief(brief())
        self.assertEqual(Path(resolved["reference_root"]), ROOT)
        paths = [entry["path"] for entry in resolved["references"]]
        self.assertEqual([path for path in paths if path.startswith("brands/")], ["brands/atlas.md"])
        self.assertEqual([path for path in paths if path.startswith("media/")], ["media/ui.md", "media/world-motifs.md"])
        self.assertEqual([path for path in paths if path.startswith("recipes/")], ["recipes/connect.md"])
        self.assertFalse(any(path.startswith("integrations/") for path in paths))
        self.assertNotIn("figure", resolved)
        self.assertTrue(resolved["assets"])
        self.assertTrue(all(asset["symbol"] == "A01" for asset in resolved["assets"]))

    def test_world_continuity_is_resolved_without_forcing_motifs(self):
        import re
        path = "foundations/world-continuity.md"
        for brand in ("atlas", "vivia", "play", "studio"):
            with self.subTest(brand=brand):
                resolved = resolve_brief(brief(brand=brand))
                self.assertIn(path, [entry["path"] for entry in resolved["references"]])
                checks = [v for v in resolved["review_checklist"] if "VDS-WLD-001" in v]
                self.assertEqual(len(checks), 1)
                self.assertIn("世界観モチーフを使う場合", checks[0])
                self.assertIn("適用外", checks[0])
        text = (ROOT / path).read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^## (VDS-WLD-\d{3}) —", text, re.M),
                         [f"VDS-WLD-{i:03d}" for i in range(1, 21)])
        self.assertNotIn("motif", read_json(ROOT / "schema/brief.schema.json")["properties"])

    def test_figure_opt_in_keeps_semantics_and_delivery_profile(self):
        for delivery, profile in {"browser": "default", "chat": "inline-chat", "projection": "presentation", "print": "editorial"}.items():
            with self.subTest(delivery=delivery):
                resolved = resolve_brief(brief(artifact="figure", delivery=delivery))
                self.assertEqual(resolved["figure"]["spec"], "fig-design-system@0.1.0")
                self.assertEqual(resolved["figure"]["profile"], profile)
                self.assertEqual(resolved["figure"]["embedding_surface"], "#FFFFFF")
                self.assertIn(f"integrations/fig/vendor/profiles/{profile}.md", [r["path"] for r in resolved["references"]])
        self.assertIn("figure", resolve_brief(brief(contains_figure=True)))
        self.assertIn("VD-FIG-001", {v.code for v in validate_brief(brief(figure_profile="vivia"), integrity=False)})

    def test_identity_roles_and_concept_scope(self):
        concept = {"symbol": "B01-R1", "purpose": "concept"}
        self.assertIn("VD-IDENTITY-001", {v.code for v in validate_brief(brief(identity=concept), integrity=False)})
        self.assertIn("VD-IDENTITY-001", {v.code for v in validate_brief(brief(brand="vivia", artifact="website", identity={"symbol": "A01", "purpose": "concept"}), integrity=False)})
        resolved = resolve_brief(brief(brand="vivia", artifact="website", identity=concept))
        self.assertEqual({asset["symbol"] for asset in resolved["assets"]}, {"B01-R1"})
        self.assertEqual(resolve_brief(brief(identity={"symbol": "none", "purpose": "none"}))["assets"], [])

    def test_formats_are_constrained_by_both_artifact_and_delivery(self):
        cases = [("article", "chat", "html", False), ("slides", "projection", "html", True),
                 ("brand-asset", "print", "svg", True), ("ui", "browser", "svg", False),
                 ("figure", "projection", "mermaid", True)]
        for artifact, delivery, output, expected in cases:
            with self.subTest(artifact=artifact, delivery=delivery, output=output):
                self.assertEqual(not validate_brief(brief(artifact=artifact, delivery=delivery, outputs=[output]), integrity=False), expected)
        self.assertTrue(validate_brief(brief(outputs=["pptx"]), integrity=False))

    def test_static_delivery_preserves_final_identity_state(self):
        for delivery in ["print", "chat"]:
            with self.subTest(delivery=delivery):
                resolved = resolve_brief(brief(artifact="document", delivery=delivery, motion="standard"))
                self.assertEqual(resolved["motion"]["effective"], "static")
                self.assertTrue(resolved["motion"]["identity_final_state"])
        self.assertEqual(resolve_brief(brief())["motion"]["effective"], "reduced")
        self.assertEqual(resolve_brief(brief(motion="standard"))["motion"]["effective"], "standard")


class InputTests(unittest.TestCase):
    def test_ambiguous_or_executable_yaml_and_json_are_rejected(self):
        cases = [("json", '{"brand":"atlas","brand":"play"}'), ("yaml", "brand: atlas\nbrand: play\n"),
                 ("yaml", "a: &a hello\nb: *a\n"), ("yaml", "a: {<<: {x: y}}\n"),
                 ("yaml", "1: invalid\n"), ("yaml", "a: !!python/object/apply:os.system [echo]\n"),
                 ("json", '{"a":NaN}'), ("json", '[]'), ("json", '{"a":"\\u0000"}')]
        with tempfile.TemporaryDirectory() as directory:
            for extension, text in cases:
                with self.subTest(text=text):
                    path = Path(directory) / ("brief." + extension)
                    path.write_text(text, encoding="utf-8")
                    with self.assertRaises(DesignError):
                        load_brief(path)

    def test_valid_json_yaml_match_and_resource_limits_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            j, y = root / "brief.json", root / "brief.yaml"
            j.write_text(json.dumps(BRIEF, ensure_ascii=False), encoding="utf-8")
            y.write_text("\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in BRIEF.items()), encoding="utf-8")
            self.assertEqual(load_brief(j), load_brief(y))
            j.write_text('{"large":"' + "x" * (256 * 1024) + '"}', encoding="utf-8")
            with self.assertRaises(DesignError):
                load_brief(j)
            j.write_text('{"x":' * 34 + '0' + '}' * 34, encoding="utf-8")
            with self.assertRaises(DesignError):
                load_brief(j)

    def test_cli_invalid_input_has_nonzero_exit_and_json_diagnostic(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps(brief(artifact="ui", delivery="print")), encoding="utf-8")
            result = subprocess.run([sys.executable, str(ROOT / "scripts/design.py"), "validate", str(path), "--json"], cwd=directory, capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            report = json.loads(result.stdout)
            self.assertFalse(report["valid"])
            self.assertIn("VD-DELIVERY-001", {issue["code"] for issue in report["issues"]})


class IntegrityTests(unittest.TestCase):
    def test_missing_changed_or_escaping_approved_asset_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets").mkdir()
            asset = root / "assets/original.svg"
            asset.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
            registry = {"version": VERSION, "baseline": BASELINE, "assets": [{"id": "original", "path": "assets/original.svg", "sha256": sha256(asset), "status": "approved"}]}
            (root / "assets/registry.json").write_text(json.dumps(registry))
            self.assertEqual(registry_issues(root), [])
            asset.write_text("changed")
            self.assertIn("VD-HASH-001", {issue.code for issue in registry_issues(root)})
            asset.unlink()
            self.assertIn("VD-ASSET-001", {issue.code for issue in registry_issues(root)})
            registry["assets"][0]["path"] = "../outside.svg"
            (root / "assets/registry.json").write_text(json.dumps(registry))
            self.assertIn("VD-ASSET-001", {issue.code for issue in registry_issues(root)})

    def test_reference_symlink_cannot_escape_distribution(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / "reference"
            root.mkdir()
            outside = base / "outside.md"
            outside.write_text("outside")
            (root / "escape.md").symlink_to(outside)
            for relative in ["../outside.md", "escape.md", str(outside)]:
                with self.subTest(relative=relative), self.assertRaises(DesignError):
                    local_file(root, relative)

    def test_pinned_figure_runtime_detects_hash_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(ROOT / "integrations/fig", root / "integrations/fig", ignore=shutil.ignore_patterns("__pycache__"))
            self.assertEqual(fig_integrity_issues(root), [])
            file = root / "integrations/fig/vendor/tokens/design-tokens.json"
            file.write_text(file.read_text() + "\n")
            self.assertIn("VD-HASH-001", {issue.code for issue in fig_integrity_issues(root)})

    def test_brand_values_stay_exact_and_text_roles_are_readable(self):
        source = read_json(ROOT / "tokens/design-tokens.json")
        baseline = read_json(ROOT / "tokens/baseline-v0.4.18.json")
        self.assertEqual(source["primitives"]["brands"], baseline["brands"])
        self.assertEqual(source["baseline_tokens_sha256"], sha256(ROOT / "tokens/baseline-v0.4.18.json"))
        report = contrast_report()
        self.assertEqual({row["brand"] for row in report}, {"vivia", "atlas", "play", "studio"})
        self.assertTrue(all(row["pass"] for row in report), [row for row in report if not row["pass"]])
        self.assertEqual(resolve_tokens("vivia")["roles"]["identity"], {"forest": "#192822", "ivory": "#F1EEE5"})
        self.assertEqual(source["primitives"]["accents"]["discovery"], "#B95740")
        self.assertEqual(resolve_tokens("vivia")["roles"]["atmosphere"]["accent"], "#D47C63")

    def test_material_expression_tokens(self):
        p = resolve_tokens("atlas")["motion"]["materialExpression"]
        self.assertGreater(p["taper"]["rootWidthPx"], p["taper"]["tipWidthPx"])
        self.assertEqual(p["contour"]["stonePlanes"], 3)
        r = p["response"]
        self.assertGreater(r["leaf"]["gain"], r["grass"]["gain"])
        self.assertGreater(r["grass"]["gain"], r["branch"]["gain"])
        self.assertEqual(r["stone"]["gain"], 0)
        self.assertLess(r["leaf"]["onsetFraction"], r["branch"]["onsetFraction"])
        self.assertEqual(p["geometry"], "preserve-peripheral-world")
        self.assertEqual(p["reflection"]["innerAlpha"], 0)

    def test_peripheral_world_tokens(self):
        p = resolve_tokens("atlas")["motion"]["peripheralWorld"]
        self.assertEqual(p["composition"], "asymmetric")
        self.assertLessEqual(p["geometry"]["edgeRatio"], .15)
        self.assertLessEqual(p["geometry"]["mobileEdgeRatio"], p["geometry"]["edgeRatio"])
        self.assertEqual(p["branch"]["side"], "upper-left")
        self.assertEqual(p["grass"]["side"], "lower-left")
        self.assertEqual(p["stone"]["side"], "right-middle")
        self.assertEqual(p["motion"], "existing-wind-only")
        self.assertEqual(p["reducedMotion"], "static-periphery")

    def test_epistemic_resonance_tokens(self):
        p = resolve_tokens("atlas")["motion"]["epistemicResonance"]
        self.assertEqual(p["generation"], "none")
        self.assertEqual(sum(v for k, v in p["encounter"].items() if k != "minAgeGapDays"), 100)
        self.assertEqual(sum(p["age"][k] for k in ("seeded", "recent", "middle", "old")), 100)
        self.assertEqual(p["selection"]["explicitPage"], "波紋の種子")
        self.assertEqual(p["selection"]["minChars"], 12)
        self.assertEqual(p["selection"]["maxChars"], 80)

    def test_epistemic_fragment_tokens(self):
        p = resolve_tokens("atlas")["motion"]["epistemicFragment"]
        self.assertEqual(p["selection"]["sourcePriority"], ["stored-body", "stored-excerpt"])
        self.assertEqual(p["selection"]["fallback"], "skip")
        self.assertLessEqual(p["selection"]["minChars"], p["selection"]["maxChars"])
        self.assertEqual(p["timingSeconds"]["charsPerSecond"], 6)
        self.assertEqual(p["display"]["desktopMax"], 3)
        self.assertEqual(p["display"]["mobileMax"], 2)
        self.assertEqual(p["identity"], "article-id-and-fragment-location")

    def test_modes_of_encounter(self):
        import re
        path = "media/world-motifs.md"
        result = resolve_brief(brief())
        self.assertIn(path, [r["path"] for r in result["references"]])
        self.assertTrue(any("VDS-WLD-101" in r for r in result["review_checklist"]))
        self.assertEqual(re.findall(r"^## (VDS-WLD-\d{3}) —", (ROOT / path).read_text(encoding="utf-8"), re.M),
                         [f"VDS-WLD-{i:03d}" for i in range(101, 301)])
        motion = resolve_tokens("atlas")["motion"]
        self.assertEqual(motion["wandering"]["settleMaxMs"], 250)
        self.assertEqual(motion["wanderingWorld"]["gridSize"], 9)
        self.assertEqual(motion["wanderingWorld"]["lookMaxDeg"], 60)
        self.assertEqual(motion["wanderingWorld"]["quietEdgeFraction"], 0.38)
        flow = motion["wanderingFlow"]
        self.assertFalse(flow["junctionStop"])
        self.assertEqual(flow["maxOutgoingAlternatives"], 1)
        self.assertEqual(flow["maxVisibleChoices"], 1)
        self.assertTrue(any("VDS-WLD-121" in r for r in result["review_checklist"]))
        landscape = motion["wanderingLandscape"]
        self.assertEqual(landscape["topology"]["maxDetours"], 4)
        self.assertEqual(landscape["topology"]["detourSpanNodes"], 7)
        self.assertEqual(landscape["composition"]["maxVisibleDetourControls"], 1)
        self.assertEqual(landscape["visibility"]["articleVisibleMin"], 4)
        self.assertTrue(any("VDS-WLD-127" in r for r in result["review_checklist"]))
        self.assertTrue(any("VDS-WLD-113" in r for r in result["review_checklist"]))
        self.assertEqual(motion["shoreline"]["historyMax"], 42)
        liminal = motion["shorelineLiminal"]
        self.assertEqual(liminal["encounter"]["historyMax"], 42)
        self.assertTrue(liminal["comfort"]["allowSparseIndividualFoam"])
        self.assertFalse(liminal["comfort"]["highDensityClosedContours"])
        self.assertTrue(any("VDS-WLD-135" in r for r in result["review_checklist"]))
        self.assertEqual(motion["bottleArrival"]["maxConcurrent"], 1)
        self.assertEqual(motion["corridor"]["poolMax"], 20)
        self.assertEqual(motion["corridor"]["visibleMax"], 5)
        self.assertFalse(motion["corridor"]["autoWalk"])
        self.assertTrue(any("VDS-WLD-195" in r for r in result["review_checklist"]))
        galaxy = motion["galaxy"]
        self.assertEqual(galaxy["light"]["brightness"]["datum"], "link-count")
        self.assertEqual(galaxy["light"]["brightness"]["scale"], "logarithmic")
        self.assertFalse(galaxy["light"]["spikes"]["fixedThreshold"])
        self.assertEqual(galaxy["colour"]["gold"], "candidate-only")
        self.assertIn("age-colour", galaxy["rejected"])
        self.assertEqual(galaxy["tuning"]["status"], "reader-implemented")
        self.assertEqual(galaxy["tuning"]["spikeCount"], 5)
        self.assertEqual(galaxy["tuning"]["namedGalaxiesWholeView"], 3)
        self.assertEqual(galaxy["tuning"]["lightIntensity"]["status"], "reader-implemented")
        self.assertEqual(galaxy["tuning"]["lightIntensity"]["spikePeakAlpha"], 0.7)
        self.assertEqual(galaxy["depth"]["datum"], "page-creation-day")
        self.assertEqual(galaxy["depth"]["direction"], "far-is-older")
        self.assertFalse(galaxy["depth"]["ambientRocking"])
        self.assertEqual(galaxy["tuning"]["tiltInitialDeg"], 55)
        self.assertEqual(galaxy["tuning"]["tiltMaxDeg"], 85)
        self.assertLess(galaxy["tuning"]["tiltMaxDeg"], 90)
        self.assertEqual(galaxy["depth"]["constellation"], "leans-about-its-observer-with-the-same-datum")
        self.assertTrue(galaxy["depth"]["tiltCarriedBetweenGalaxyAndConstellation"])
        self.assertEqual(galaxy["opening"]["view"], "from-inside-not-the-whole")
        self.assertGreater(galaxy["tuning"]["openingDiscOfFrameWidth"], 1)
        self.assertIn("fit-icon", galaxy["opening"]["wholeView"])
        self.assertFalse(galaxy["sheet"]["sideColumn"])
        self.assertIn("close-icon", galaxy["sheet"]["closes"])
        self.assertTrue(galaxy["fullscreen"]["legendOnPage"])
        self.assertLessEqual(galaxy["tuning"]["tiltInitialDeg"], galaxy["tuning"]["tiltMaxDeg"])
        self.assertEqual(galaxy["colour"]["incomingCore"], "soft-band-of-light")
        self.assertFalse(galaxy["tuning"]["incomingBand"]["lineRing"])
        self.assertFalse(galaxy["constellation"]["fullRings"])
        self.assertEqual(galaxy["timeBand"]["form"], "band-of-light-not-a-chart")
        self.assertIn("native-range", galaxy["timeBand"]["underlying"])
        self.assertFalse(galaxy["controls"]["newColour"])
        self.assertEqual(galaxy["tuning"]["controlPx"], 44)
        self.assertIn("chosen-star", galaxy["fullscreen"]["keeps"])
        self.assertIn("legend", galaxy["fullscreen"])
        self.assertEqual(galaxy["sheet"]["opens"], "small")
        self.assertEqual(galaxy["sheet"]["withLegend"], "mutually-exclusive")
        self.assertLessEqual(galaxy["tuning"]["sheetMaxHeightShare"], 0.6)
        self.assertIn("VDS-UIX-006", (ROOT / "media/ui.md").read_text(encoding="utf-8"))
        self.assertIn("VDS-UIX-007", (ROOT / "media/ui.md").read_text(encoding="utf-8"))
        interface = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["systems"]["interface"]
        self.assertGreaterEqual(int(interface["viewHead"]["row"].removesuffix("px")), int(interface["target"].removesuffix("px")))
        sky = motion["sky"]
        self.assertIsNone(sky["scenery"]["datum"])
        self.assertFalse(sky["articleStar"]["twinkle"])
        self.assertEqual(sky["halo"]["datum"], "observer-acts")
        self.assertFalse(sky["bridge"]["drawnInSky"])
        self.assertEqual(sky["twinkle"]["exceptionTo"], ["VDS-MOT-104", "VDS-MOT-105"])
        strata = motion["strata"]
        self.assertEqual(strata["question"], "what-the-present-thinking-stands-on")
        self.assertEqual(strata["priority"][:2], ["meaning", "fidelity-as-constraint"])
        self.assertFalse(strata["vertical"]["timeScale"])
        self.assertEqual(strata["vertical"]["direction"], "newest-on-top")
        self.assertEqual(strata["layer"]["thickness"]["scale"], "approximate")
        self.assertFalse(strata["seam"]["ruledLine"])
        self.assertEqual(strata["colour"]["source"], "existing-vivia-tokens")
        self.assertEqual(strata["colour"]["hues"], 1)
        self.assertFalse(strata["colour"]["borrowedMaterialColour"])
        self.assertFalse(strata["colour"]["gold"])
        self.assertEqual(strata["returning"]["shownAs"], "titles")
        self.assertFalse(strata["returning"]["joinedByLine"])
        self.assertFalse(any(strata["chartVocabulary"].values()))
        self.assertFalse(strata["boundary"]["depthTiltGlowInStrata"])
        self.assertIn("fidelity-as-the-aim", strata["rejected"])
        self.assertIn("borrowed-earth-brown", strata["rejected"])
        self.assertEqual(strata["tuning"]["status"], "reader-implemented")
        self.assertGreaterEqual(strata["tuning"]["contrastDay"]["palestEchoOnDarkest"], 4.5)
        self.assertEqual(strata["distance"]["near"]["question"], "the-rhythm-of-the-writing")
        self.assertFalse(strata["distance"]["far"]["datesAndGapFigures"])
        self.assertEqual(strata["near"]["gap"]["shownAs"], ["length", "figure"])
        self.assertFalse(strata["near"]["gap"]["explanatoryWordOnScreen"])
        self.assertIn("accessible-name", strata["near"]["gap"]["wordKeptIn"])
        self.assertEqual(strata["controls"]["distance"]["shownAs"], "one-core-in-three-parts")
        self.assertEqual(len(strata["controls"]["distance"]["parts"]), 3)
        self.assertFalse(strata["controls"]["distance"]["circle"])
        self.assertFalse(strata["controls"]["current"]["toneAlone"])
        self.assertEqual(strata["controls"]["layer"]["pressChosenAgain"], "one-step-nearer")
        self.assertIn("press-outside", strata["controls"]["note"]["closes"])
        self.assertFalse(strata["controls"]["note"]["mayOverlapList"])
        self.assertIn("nearer-further-icon-pair", strata["controls"]["rejected"])
        self.assertFalse(strata["controls"]["textButtonsForScales"])
        self.assertGreaterEqual(strata["controls"]["minTargetPx"], 44)
        self.assertTrue((ROOT / "docs/strata.md").exists())
        discovery = motion["discovery"]
        self.assertEqual(discovery["pair"]["drawnBy"], "chance")
        self.assertFalse(discovery["pair"]["chosenByReader"])
        self.assertFalse(discovery["pair"]["selectedForLikelyConnection"])
        self.assertEqual(discovery["screen"]["role"], "before-the-collision")
        self.assertFalse(discovery["screen"]["drawsTheCollision"])
        self.assertEqual(discovery["approach"]["ends"], "short-of-touching")
        self.assertFalse(discovery["approach"]["movesAfterStop"])
        self.assertEqual(discovery["approach"]["reducedMotion"], "starts-at-rest")
        self.assertEqual(discovery["approach"]["returnedPair"], "shorter-and-from-nearer")
        self.assertEqual(discovery["change"]["leaving"], "part-without-meeting")
        self.assertFalse(discovery["change"]["instantSwap"])
        self.assertFalse(discovery["change"]["sidewaysSlide"])
        self.assertFalse(discovery["change"]["passedPairsShown"])
        self.assertEqual(discovery["change"]["reducedMotion"], "fade-without-movement")
        self.assertFalse(discovery["place"]["spaceBetweenMovesWithTitleLength"])
        self.assertLess(discovery["tuning"]["partingMs"], discovery["tuning"]["settleMs"]["again"])
        self.assertLess(discovery["tuning"]["settleMs"]["again"], discovery["tuning"]["settleMs"]["later"])
        self.assertEqual(discovery["control"]["what"], "the-space-between")
        self.assertFalse(discovery["control"]["pairMovesOnPress"])
        self.assertGreaterEqual(discovery["control"]["minTargetPx"], 44)
        self.assertFalse(any(discovery["notShown"].values()))
        self.assertEqual(discovery["carriedText"]["asks"], "collision-not-bridge")
        self.assertFalse(discovery["network"]["kept"])
        self.assertIn("pair-chosen-by-shared-neighbours", discovery["rejected"])
        self.assertIn("collision-drawn-on-screen", discovery["rejected"])
        self.assertEqual(discovery["tuning"]["status"], "reader-implemented")
        self.assertGreater(discovery["tuning"]["settleMs"]["first"], discovery["tuning"]["settleMs"]["later"])
        self.assertTrue((ROOT / "docs/discovery.md").exists())
        garden = motion["garden"]
        self.assertEqual(garden["rules"], "VDS-WLD-253..261")
        self.assertFalse(garden["scenery"]["lineDrawnForAForm"])
        self.assertIn("lines-that-state-a-relation-or-an-order", garden["scenery"]["exempt"])
        self.assertIn("galaxy-links", garden["scenery"]["exempt"])
        self.assertFalse(garden["meaning"]["recencyShown"])
        self.assertEqual(garden["sand"]["raisedBy"], "share-of-returned-pages")
        self.assertFalse(garden["sand"]["raisedByCount"])
        self.assertFalse(garden["sand"]["ringsRoundStones"])
        self.assertFalse(garden["sand"]["vanishes"])
        self.assertFalse(garden["stones"]["moveWithReturns"])
        self.assertFalse(garden["stones"]["edgeDrawn"])
        self.assertFalse(any(garden["verdict"].values()))
        self.assertIn("link-to-the-page", garden["reading"]["gives"])
        self.assertFalse(garden["reading"]["saysWhyOrWhat"])
        self.assertFalse(garden["colour"]["possibilityGold"])
        self.assertFalse(garden["delivery"]["holdsThePage"])
        self.assertFalse(garden["delivery"]["halfMadePictureShown"])
        self.assertFalse(garden["delivery"]["swapAfterFirstPaint"])
        self.assertEqual(garden["delivery"]["shown"], "only-the-finished-picture")
        self.assertIn("scenes-that-move-from-the-start", garden["delivery"]["exempt"])
        self.assertIn("plain-scene-first-then-swapped", garden["rejected"])
        self.assertIn("仕上がった絵だけを見せ", (ROOT / "media/world-motifs.md").read_text(encoding="utf-8"))
        self.assertEqual(garden["tuning"]["status"], "reader-implemented")
        self.assertLess(garden["tuning"]["softenDays"]["from"], garden["tuning"]["softenDays"]["to"])
        self.assertGreater(garden["tuning"]["deepAtShareRatio"], 1)
        self.assertTrue((ROOT / "docs/garden.md").exists())
        self.assertFalse(sky["twinkle"]["extendsToOtherMotifs"])
        self.assertIn("reduced-motion", sky["twinkle"]["stopsOn"])
        self.assertGreater(sky["tuning"]["articleStarPx"], sky["tuning"]["sceneryStarMaxPx"])
        self.assertLessEqual(sky["tuning"]["twinkleMax"], 0.45)
        self.assertTrue(any("VDS-WLD-219" in r for r in result["review_checklist"]))
        self.assertIn("VDS-WLD-228", (ROOT / "foundations/motion.md").read_text(encoding="utf-8"))
        self.assertEqual(galaxy["colour"]["candidate"], "hollow-gold-ring")
        self.assertEqual(galaxy["light"]["spikes"]["constellation"], "observer-only")
        self.assertEqual(galaxy["light"]["mergerLight"]["visibleOn"], "merger-day-only")
        self.assertFalse(galaxy["light"]["mergerLight"]["addedMotion"])
        self.assertFalse(galaxy["constellation"]["candidateLinked"])
        self.assertEqual(len(galaxy["chronicle"]["events"]), 3)
        registry = json.loads((ROOT / "assets/registry.json").read_text(encoding="utf-8"))
        usage = {a["id"]: a["usage"] for a in registry["assets"]}
        self.assertIn("reader-favicon", usage["concept-symbol-dark"])
        self.assertNotIn("reader-favicon", usage["favicon"])
        self.assertIn("VDS-UIX-005", (ROOT / "media/ui.md").read_text(encoding="utf-8"))
        for name, light in galaxy["light"].items():
            self.assertTrue(light["datum"], name)
        self.assertTrue(any("VDS-WLD-201" in r for r in result["review_checklist"]))
        self.assertTrue((ROOT / "docs/galaxy-light.md").exists())

    def test_external_disturbance_tokens(self):
        p = resolve_tokens("atlas")["motion"]["externalDisturbance"]
        self.assertEqual(p["maxConcurrent"], 1)
        self.assertEqual(p["quietGapSeconds"], 30)
        self.assertEqual(p["semantic"], "independent-no-article-or-link")
        self.assertEqual(p["reducedMotion"], "no-disturbance")
        self.assertEqual(p["motifs"]["wind"]["layer"], "observer-periphery")
        self.assertEqual(len(p["motifs"]), 4)
        for motif in p["motifs"].values():
            self.assertLessEqual(*motif["intervalSeconds"])
            self.assertLessEqual(*motif["durationSeconds"])
            self.assertLessEqual(motif.get("ringDeformationMaxPx", 0), 2.4)

    def test_ephemeral_presence_tokens(self):
        p = resolve_tokens("atlas")["motion"]["ephemeralPresence"]
        t = p["timingSeconds"]
        self.assertAlmostEqual(t["fadeIn"] + t["hold"] + t["fadeOut"], 12.3)
        self.assertLess(t["autoMin"], t["autoMax"])
        self.assertEqual(p["wave"]["count"], 4)
        self.assertEqual(p["display"]["historyMax"], 42)
        self.assertLessEqual(p["display"]["mobileMax"], p["display"]["desktopMax"])
        self.assertEqual(p["reducedMotion"], "static-words")

    def test_epistemic_propagation_tokens(self):
        p = resolve_tokens("atlas")["motion"]["epistemicPropagation"]
        self.assertEqual(p["maxHops"], 2)
        self.assertEqual(p["maxOrigins"], 2)
        self.assertEqual(p["shared"], "direct-neighbor-intersection")
        t = p["timingSeconds"]
        self.assertLess(t["directStart"], t["sharedStart"])
        self.assertLess(t["secondaryEnd"], t["residue"])
        self.assertEqual(p["reducedMotion"], "immediate-results")

    def test_ambient_environment_is_separate_from_lp_and_interaction(self):
        motion = resolve_tokens("atlas")["motion"]
        env = motion["ambientEnvironment"]
        self.assertEqual(env["scope"], "interface.contemplative")
        self.assertEqual(env["clock"], "visible-active-time")
        self.assertEqual(env["updateIntervalMs"], 250)
        self.assertEqual(env["horizonRatio"], .79)
        self.assertEqual(env["lightPosition"]["scaleSeconds"], 240)
        self.assertEqual(env["fog"]["scaleSeconds"], 180)
        self.assertAlmostEqual(sum(env["noise"]["weights"]), 1)
        self.assertAlmostEqual(env["reflection"]["lightWeight"] + env["reflection"]["fogWeight"], 1)
        self.assertEqual(motion["atmosphere"]["sceneIntervalMs"], 7000)
        self.assertEqual(motion["interface"]["responseMs"], 160)

    def test_independent_systems_and_semantic_type(self):
        systems = resolve_tokens("atlas")["systems"]
        self.assertEqual(systems["editorial"]["radius"]["control"], "2px")
        self.assertEqual(systems["interface"]["radius"]["icon"], "999px")
        self.assertEqual(systems["interface"]["profiles"]["contemplative"]["font"], resolve_tokens("atlas")["typography"]["font_display"])
        self.assertEqual(systems["interface"]["profiles"]["exploratory"]["font"], resolve_tokens("atlas")["typography"]["font_body"])
        self.assertEqual(systems["interface"]["profiles"]["observational"]["numbers"], "tabular-nums")
        css = generate_css()
        self.assertIn("--vds-interface-radius-panel: 16px", css)
        self.assertIn("--vds-interface-profiles-contemplative-measure: 600px", css)

    def test_css_preserves_four_brand_scopes_and_reduced_motion(self):
        css = generate_css()
        for brand in ["vivia", "atlas", "play", "studio"]:
            self.assertIn(f'[data-brand="{brand}"]', css)
        for property in ["bg", "text", "muted", "panel", "primary", "on-primary", "border", "control-border", "focus"]:
            self.assertIn(f"--vds-color-{property}:", css)
        self.assertIn("--vds-space-3: 24px", css)
        self.assertIn("prefers-reduced-motion: reduce", css)
        self.assertIn("--vds-motion-response: 0ms", css)

    def test_installer_will_not_overwrite_existing_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "skills"
            existing = target / "design-create"
            existing.mkdir(parents=True)
            marker = existing / "keep.txt"
            marker.write_text("user content")
            result = subprocess.run([sys.executable, str(ROOT / "scripts/install_skill.py"), "--skill", "design-create", "--target", str(target)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(marker.read_text(), "user content")
            self.assertEqual(list(existing.iterdir()), [marker])


class GalaxySagAndContinuousTimeTest(unittest.TestCase):
    def test_sheet_bends_by_creation_day_and_time_runs_between_days(self):
        galaxy = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["motion"]["galaxy"]
        self.assertIn("265", galaxy["rules"])
        self.assertEqual(galaxy["depth"]["datum"], "page-creation-day")
        self.assertEqual(galaxy["depth"]["sagDatum"], "page-creation-day-only")
        self.assertFalse(galaxy["depth"]["rigidPlate"])
        self.assertIn("no-day-is-a-layer", galaxy["depth"]["sameDay"])
        self.assertIn("integral-sign-warp-without-datum", galaxy["rejected"])
        self.assertIn("not-a-record", galaxy["time"]["between"])
        self.assertEqual(galaxy["time"]["words"], "always-of-a-whole-day")
        self.assertEqual(galaxy["time"]["constellation"], "continuous-since-0.39.0")
        self.assertEqual(galaxy["time"]["reducedMotion"], "stepped")
        self.assertEqual(galaxy["tuning"]["readerPrTimeAndSag"], 140)
        text = (ROOT / "media/world-motifs.md").read_text(encoding="utf-8")
        self.assertIn("日と日のあいだも時間は進む", text)
        self.assertIn("傾けた銀河は硬い板にしない", text)


class GalaxyRevolutionAndRotationTest(unittest.TestCase):
    def test_time_turns_the_figure_and_a_returned_page_is_flattened(self):
        galaxy = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["motion"]["galaxy"]
        self.assertIn("271..273", galaxy["rules"])
        orbit = galaxy["orbit"]
        self.assertEqual(orbit["scope"], "constellation-only")
        self.assertEqual(orbit["revolution"]["driver"], "time-control-only")
        self.assertFalse(orbit["revolution"]["ambient"])
        self.assertFalse(orbit["revolution"]["speedFromDistance"])
        self.assertFalse(orbit["way"]["fullCircle"])
        self.assertEqual(orbit["rotation"]["datum"], "days-from-writing-to-last-touch")
        self.assertEqual(orbit["rotation"]["independentOf"], "link-count")
        self.assertFalse(orbit["rotation"]["spins"])
        self.assertIn("ambient-orbit", orbit["rejected"])
        self.assertEqual(orbit["reducedMotion"], "stepped")
        self.assertEqual(galaxy["tuning"]["orbit"]["status"], "reader-implemented")
        self.assertEqual(galaxy["tuning"]["orbit"]["readerPr"], 142)
        text = (ROOT / "media/world-motifs.md").read_text(encoding="utf-8")
        self.assertIn("時間が星を回す", text)
        self.assertIn("弧は通ってきた道", text)
        self.assertIn("手が入ったページは平たい", text)


class OffingIslandsTest(unittest.TestCase):
    def test_distance_is_time_and_coming_nearer_does_not_clear_the_haze(self):
        offing = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["motion"]["offing"]
        self.assertEqual(offing["rules"], "VDS-WLD-277..283,285..287")
        self.assertEqual(offing["distance"]["means"], "time-since-the-island's-own-last-page")
        self.assertEqual(offing["distance"]["mixedWith"], [])
        self.assertFalse(offing["distance"]["neglectShown"])
        self.assertFalse(offing["distance"]["promptsToWrite"])
        self.assertEqual(offing["islands"]["source"], "the-map's-islands")
        self.assertFalse(offing["islands"]["droppedFromThePicture"])
        self.assertFalse(offing["islands"]["evenSpacing"])
        self.assertEqual(offing["haze"], {"means": "time", "clearsWhenNearer": False, "size": "where-the-reader-is"})
        self.assertNotIn("pastHorizon", offing)
        self.assertNotIn("water", offing)
        self.assertFalse(offing["farther"]["vanishes"])
        self.assertFalse(offing["farther"]["sameDistanceInARow"])
        self.assertFalse(offing["farther"]["passThroughEachOther"])
        self.assertFalse(offing["distance"]["capped"])
        self.assertEqual(offing["hand"]["card"], ["title", "when-written", "way-out-to-the-page"])
        self.assertFalse(offing["hand"]["textButtons"])
        self.assertTrue(offing["hand"]["keyboardSameWays"])
        self.assertGreaterEqual(offing["hand"]["minTargetPx"], 44)
        self.assertFalse(offing["time"]["ambientPlay"])
        self.assertTrue(offing["time"]["changedTogetherWhenReady"])
        self.assertEqual(offing["time"]["play"]["startedBy"], "the-reader")
        self.assertEqual(offing["air"]["passes"], "only-the-cloud-below")
        self.assertFalse(offing["air"]["idle"]["sidewaysDrift"])
        self.assertFalse(offing["air"]["moving"]["runsPastAndBack"])
        self.assertFalse(offing["air"]["waves"])
        self.assertFalse(offing["rock"]["topSheetOverTheEdge"])
        self.assertFalse(offing["shadow"]["disc"])
        self.assertFalse(offing["stones"]["lineBetweenIslands"])
        self.assertFalse(offing["scenery"]["gold"])
        self.assertEqual(offing["tuning"]["status"], "reader-implemented")
        self.assertEqual(offing["tuning"]["readerPrs"], [120, 134, 155, 157, 161, 162, 163])
        text = (ROOT / "media/world-motifs.md").read_text(encoding="utf-8")
        for heading in ("遠さは、最後に書いてからの時間", "島は、地図の島", "寄っても、霞は晴れない", "遠い島は小さく淡く、消えず、並ばない",
                        "見回す、寄る、原文へ出る", "過去の日は、同じ街の少ない部屋", "島は静かに浮き、流れるのは雲",
                        "平らな所が地面、急な所は岩", "影は、島そのものの形", "同じページを持つ島のあいだの石"):
            self.assertIn(heading, text)


class WrittenOverTest(unittest.TestCase):
    def test_colour_changes_with_the_layer_and_play_never_starts_by_itself(self):
        traces = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["motion"]["traces"]
        self.assertEqual(traces["rules"], "VDS-WLD-266..270,274..276,284,288")
        self.assertEqual(traces["modes"], ["overwrite"])
        self.assertFalse(traces["words"]["byHand"])
        self.assertFalse(traces["words"]["byReader"])
        self.assertTrue(traces["writing"]["positionsFixedAcrossDays"])
        self.assertEqual(traces["meaning"]["positionTiltSize"], "none")
        colour = traces["colour"]
        self.assertEqual(colour["default"], "layers")
        self.assertEqual(colour["gold"], "candidates-only")
        self.assertTrue(colour["monochrome"])
        self.assertFalse(colour["monochromeInLayers"])
        self.assertFalse(colour["day"]["red"])
        for name in ("red", "sand"):
            self.assertNotIn(name, colour["day"]["families"])
            self.assertNotIn(name, colour["day"]["offered"])
        self.assertEqual(colour["night"]["character"], "pale")
        self.assertIn("mono", colour["day"]["offered"])
        self.assertIn("mono", colour["night"]["offered"])
        self.assertFalse(traces["play"]["ambient"])
        self.assertEqual(traces["play"]["reducedMotion"], "one-day-steps")
        self.assertEqual(traces["name"], {"screen": "覆字", "pack": "痕跡", "question": "何をくり返し書いてきたか"})
        self.assertEqual(traces["tuning"]["status"], "reader-implemented")
        self.assertEqual(traces["tuning"]["readerPrs"], [149, 152, 153, 154, 156, 169])
        self.assertFalse(traces["repeat"]["default"])
        self.assertFalse(traces["repeat"]["startsPlaying"])
        self.assertGreater(traces["tuning"]["repeatRestMs"], 0)
        settings = traces["settings"]
        self.assertEqual(len(settings["size"]), 3)
        self.assertEqual(len(settings["speed"]), 3)
        self.assertEqual(settings["meaning"], "none")
        self.assertFalse(settings["startsPlaying"])
        self.assertEqual(traces["tuning"]["playSecondsBySpeed"][1], traces["tuning"]["playSeconds"])
        self.assertEqual(traces["play"]["progress"], "continuous-every-frame; played-or-dragged")
        self.assertNotIn("playFps", traces["tuning"])
        text = (ROOT / "media/world-motifs.md").read_text(encoding="utf-8")
        for heading in ("一回書いたら一つの字", "一続きに書き、上から覆う", "色は層とともに替わる", "昼は大胆に、夜は淡く", "書いた順に再生する", "大きさと速さは読む人が選ぶ"):
            self.assertIn(heading, text)
        self.assertNotIn("同じ記録を四つの材質で", text)


class ReadingTypefaceTest(unittest.TestCase):
    def test_the_reader_sends_the_face_and_marks_the_one_to_open_with(self):
        face = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["systems"]["interface"]["typeface"]
        self.assertEqual(face["rules"], "VDS-TYP-108")
        self.assertEqual(face["control"]["act"], "send-to-the-next")
        self.assertFalse(face["control"]["list"])
        self.assertFalse(face["control"]["card"])
        self.assertEqual(face["default"]["first"], "mincho")
        self.assertFalse(face["default"]["sendingKeeps"])
        self.assertEqual(face["default"]["kept"], "on-the-device-only")
        self.assertNotIn("controls", face["changes"])
        self.assertIn("controls", face["unchanged"])
        self.assertIsNone(face["meaning"])
        self.assertFalse(face["delivery"]["otherHosts"])
        self.assertEqual(face["delivery"]["beforeFirstPress"], "nothing-is-fetched")
        tuning = face["tuning"]
        self.assertEqual(tuning["status"], "reader-implemented")
        self.assertEqual(tuning["readerPrs"], [197])
        self.assertEqual(tuning["faces"], len(tuning["deviceFaces"]) + len(tuning["bundledFaces"]))
        self.assertGreaterEqual(tuning["targetPx"], 44)
        text = (ROOT / "foundations/typography.md").read_text(encoding="utf-8")
        self.assertIn("## VDS-TYP-108 —", text)
        self.assertNotIn("全文展開まで明朝を維持する", text)


class SeamsTest(unittest.TestCase):
    def test_reading_happens_at_the_seam_and_only_the_neighbour_changes(self):
        seams = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["motion"]["seams"]
        self.assertEqual(seams["rules"], "VDS-WLD-289..292")
        self.assertFalse(seams["seam"]["isALink"])
        self.assertFalse(seams["seam"]["claimsAConnection"])
        self.assertEqual(seams["meet"]["place"], "at-the-seam")
        self.assertFalse(seams["meet"]["markOnSeam"])
        self.assertEqual(seams["neighbour"]["keeps"], "the-passage-being-read")
        self.assertFalse(seams["neighbour"]["offeredInOwnOrder"])
        self.assertFalse(seams["carry"]["ownOrder"]["sentElsewhere"])
        self.assertTrue(seams["carry"]["ownOrder"]["erasable"])
        self.assertFalse(seams["carry"]["pair"]["asksForABridge"])
        self.assertFalse(seams["picture"]["carriesData"])
        self.assertEqual(seams["tuning"]["status"], "reader-implemented")
        self.assertEqual(seams["tuning"]["readerPrs"], [184, 186])
        low, high = seams["tuning"]["sharedLineRange"]
        self.assertTrue(low < seams["tuning"]["sharedLineAt"] < high)
        text = (ROOT / "media/world-motifs.md").read_text(encoding="utf-8")
        for rule in range(289, 293):
            self.assertIn(f"## VDS-WLD-{rule} —", text)


class OwnTimeTest(unittest.TestCase):
    def test_each_page_keeps_its_own_time_as_a_tumbling_fragment(self):
        own = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["motion"]["kakkoku"]
        self.assertEqual(own["rules"], "VDS-WLD-293..300")
        self.assertEqual(len(own["moment"]["kinds"]), 3)
        self.assertFalse(own["time"]["sharedYardstick"])
        self.assertFalse(own["dark"]["drawn"])
        self.assertFalse(own["dark"]["shownAsNeglect"])
        self.assertFalse(own["dark"]["asksForUpkeep"])
        self.assertFalse(own["fragment"]["asCounter"])
        self.assertFalse(own["fragment"]["asGrains"])
        self.assertFalse(own["fragment"]["gold"])
        self.assertFalse(own["fragment"]["shapeCarriesData"])
        self.assertEqual(own["motion"]["axes"], 3)
        self.assertFalse(own["motion"]["still"])
        self.assertFalse(own["motion"]["slidesOneWay"])
        self.assertTrue(own["depth"]["near"]["quiet"])
        self.assertFalse(own["depth"]["dust"]["isAPage"])
        self.assertFalse(own["light"]["commonBeat"])
        self.assertFalse(own["hand"]["stopsIt"])
        self.assertGreaterEqual(own["hand"]["minimumTarget"], 44)
        self.assertFalse(own["picture"]["smoothnessCarriesData"])
        self.assertFalse(own["picture"]["enlargedFrame"])
        self.assertEqual(own["tuning"]["status"], "reader-implemented")
        self.assertLess(own["tuning"]["nearShare"], 0.1)
        text = (ROOT / "media/world-motifs.md").read_text(encoding="utf-8")
        for rule in range(293, 301):
            self.assertIn(f"## VDS-WLD-{rule} —", text)



class FullscreenTest(unittest.TestCase):
    def test_enlarged_the_picture_is_the_screen(self):
        self.assertIn("VDS-UIX-008", (ROOT / "media/ui.md").read_text(encoding="utf-8"))
        interface = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["systems"]["interface"]
        full = interface["fullscreen"]
        self.assertEqual(full["rules"], "VDS-UIX-008")
        self.assertTrue(full["picture"]["edgeToEdge"])
        for left in ("frame", "margin", "roundedCorner", "stretched", "meaningCropped"):
            self.assertFalse(full["picture"][left], left)
        self.assertTrue(full["words"]["passesPressesThrough"])
        self.assertGreaterEqual(full["controls"]["minimumTarget"], int(interface["target"].removesuffix("px")))
        self.assertTrue(full["controls"]["opensUnderTheHead"])
        self.assertTrue(full["controls"]["escapeLeaves"])
        self.assertFalse(full["paperSheets"]["thisForm"])
        self.assertEqual(full["tuning"]["status"], "reader-implemented")
        views = full["tuning"]["views"]
        self.assertFalse(set(views["paper"]) & (set(views["bleed"]) | set(views["wordsOnThePicture"]) | set(views["wordsOnAThing"]) | set(views["ownGround"])))


class SceneAndFrameTest(unittest.TestCase):
    def test_the_picture_and_what_surrounds_it_are_kept_apart(self):
        self.assertIn("## VDS-UIX-009 —", (ROOT / "media/ui.md").read_text(encoding="utf-8"))
        part = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["systems"]["interface"]["sceneAndFrame"]
        self.assertEqual(part["rules"], "VDS-UIX-009")
        self.assertEqual(part["parts"], ["model", "scene", "frame"])
        self.assertFalse(part["scene"]["knowsTheFrame"])
        self.assertTrue(part["scene"]["writesItsOwnFrames"])
        self.assertFalse(part["frame"]["rebuiltPerView"])
        self.assertFalse(part["frame"]["redrawsTheSceneEachFrame"])
        replacing = part["replacingTheMachinery"]
        for kept in ("look", "motionMeaning", "operation", "focusOrder", "spokenNames"):
            self.assertEqual(replacing[kept], "unchanged", kept)
        self.assertTrue(replacing["comparedBeforeAndAfter"])
        self.assertTrue(replacing["visualChangesShownFirst"])
        self.assertFalse(replacing["checksLightened"])
        self.assertFalse(part["redrawnToMatchParts"])
        self.assertEqual(part["tuning"]["status"], "reader-implemented")
        views = part["tuning"]["views"]
        names = [name for group in views.values() for name in group]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(sorted(views["notApplied"]), ["shoreline", "wandering"])


class ShelfNoticeAndPackLookTest(unittest.TestCase):
    def setUp(self):
        self.ui = (ROOT / "media/ui.md").read_text(encoding="utf-8")
        self.interface = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["systems"]["interface"]

    def test_a_view_says_in_its_own_unit_what_it_cannot_draw(self):
        self.assertIn("## VDS-UIX-011 —", self.ui)
        part = self.interface["shelfNotice"]
        self.assertEqual(part["rules"], "VDS-UIX-011")
        self.assertFalse(part["sharedMeasureAcrossScreens"])
        self.assertEqual(part["states"], ["none", "thin"])
        self.assertTrue(part["thresholdsDerivedFromTheRecord"])
        shelf = part["shelf"]
        self.assertTrue(shelf["onlyPacksNotAdded"] and shelf["onlyPacksWithLackingScreens"])
        self.assertFalse(shelf["hidesTheScreen"] or shelf["blocksAdding"])
        self.assertTrue(part["screen"]["opens"] and part["screen"]["saysTheSameSentence"])
        self.assertFalse(part["screen"]["fillsWithRandom"])
        for urged in ("writing", "progress", "countdown"):
            self.assertFalse(part["urges"][urged], urged)
        self.assertFalse(part["speaksForScreensThatNameNoAmount"])
        tuning = part["tuning"]
        self.assertEqual(tuning["status"], "reader-implemented")
        self.assertEqual(sorted(tuning["screens"]), ["kakkoku", "towers", "traces"])
        measured = tuning["measured"]
        self.assertEqual(measured["screensMeasured"] + measured["screensNotMeasured"], 39)
        self.assertEqual(measured["at300"], {"none": [], "thin": []})

    def test_a_pack_may_name_the_colours_around_its_pictures(self):
        self.assertIn("## VDS-UIX-012 —", self.ui)
        part = self.interface["packLook"]
        self.assertEqual(part["rules"], "VDS-UIX-012")
        self.assertTrue(part["wholeSetOnly"])
        for kept_out in ("onTools", "onOtherPacks", "tellsThePicture", "typeface", "encodesData"):
            self.assertFalse(part[kept_out], kept_out)
        self.assertTrue(part["wordmarkFollowsScheme"] and part["themeColourFollowsGround"])
        tuning = part["tuning"]
        self.assertEqual(tuning["status"], "reader-implemented")
        self.assertEqual(sorted(tuning["packs"]), ["matter"])
        for name, look in tuning["packs"].items():
            self.assertIn(look["scheme"], part["schemes"], name)
            self.assertEqual(sorted(look["colors"]), sorted(part["names"]), name)
            for value in look["colors"].values():
                self.assertRegex(value, r"^#[0-9A-F]{6}$")
        self.assertEqual(len(tuning["packs"]) + len(tuning["packsWithoutLook"]), 5)


class ReadingNoteTest(unittest.TestCase):
    def test_every_view_has_one_i_with_one_name(self):
        self.assertIn("## VDS-UIX-010 —", (ROOT / "media/ui.md").read_text(encoding="utf-8"))
        part = json.loads((ROOT / "tokens/design-tokens.json").read_text(encoding="utf-8"))["systems"]["interface"]["readingNote"]
        self.assertEqual(part["rules"], "VDS-UIX-010")
        self.assertEqual(part["icon"]["perView"], 1)
        self.assertTrue(part["icon"]["legendIconServesAsIt"])
        self.assertGreaterEqual(part["icon"]["minimumTarget"], 44)
        self.assertTrue(part["name"]["oneNameAcrossViews"])
        self.assertFalse(part["opening"]["opensByItself"])
        self.assertEqual(sorted(part["opening"]["closesBy"]), ["escape", "pressing-elsewhere", "the-icon-again"])
        self.assertTrue(part["opening"]["escapeReturnsFocusToTheIcon"])
        self.assertFalse(part["opening"]["stopsThePicture"])
        self.assertEqual(len(part["says"]["topics"]), 3)
        self.assertLessEqual(part["says"]["pairs"]["maximum"], 5)
        for kept_out in ("factsOnlyInTheNote", "numbers", "tour", "explainsWhatTheViewLeavesUnexplained"):
            self.assertFalse(part["says"][kept_out], kept_out)
        self.assertFalse(part["entrancePage"]["icon"])
        tuning = part["tuning"]
        self.assertEqual(tuning["status"], "reader-implemented")
        views = tuning["views"]
        names = [name for group in views.values() for name in group]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(len(views["note"]) + len(views["legend"]) + len(views["ownHelp"]), 39)
        self.assertEqual(views["none"], ["entrance"])


if __name__ == "__main__":
    unittest.main()
