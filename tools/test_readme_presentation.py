#!/usr/bin/env python3
"""Keep generated landing pages bounded, navigable, localized, and source-faithful."""
import json
import re
import unittest
from pathlib import Path
from datetime import datetime
from urllib.parse import unquote, urlsplit
from readme_presentation import DISCOVERY_ORDER, HOMEPAGE_FAMILIES, VERSION_ORDER, _date_desc, _full_day, family_sections, latest_section, main_case_rows, version_anchor, source_spotlights
from readme_presentation import work_type_of, type_sections, TYPE_ORDER

ROOT = Path(__file__).resolve().parents[1]
LOCALES = ('en', 'zh-CN', 'zh-TW', 'ja', 'ko')


def readme_path(lang):
    return ROOT / ('README.md' if lang == 'en' else f'README.{lang}.md')


def anchors(text):
    found = set(re.findall(r'<a id="([^"]+)"', text))
    # Local targets use simple headings or explicit IDs. GitHub prefixes DOM IDs
    # with user-content-, but fragments use the unprefixed spelling.
    for heading in re.findall(r'^#{1,6}\s+(.+)$', text, re.M):
        heading = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
        found.add(heading)
    return found


class ReadmePresentationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / 'docs/data/community-cases.json').read_text())
        cls.rows = main_case_rows(cls.catalog)

    def test_landing_pages_are_bounded_and_have_the_same_navigation(self):
        expected = None
        for lang in LOCALES:
            text = readme_path(lang).read_text()
            self.assertLessEqual(len(text.splitlines()), 400, lang)
            # Eight model-family tables plus licensed supplemental rows in five languages.
            self.assertLessEqual(len(text.encode()), 50 * 1024, lang)
            self.assertEqual(len(re.findall(r'^# ', text, re.M)), 1)
            self.assertEqual(text.count('<table'), len(HOMEPAGE_FAMILIES), lang)
            self.assertNotIn('|---', text, lang)
            self.assertEqual(text.count('<!-- readme-tech-visualizer:start -->'), 1)
            self.assertEqual(text.count('<!-- readme-tech-visualizer:end -->'), 1)
            self.assertLess(text.index('github.io/'), text.index('id="examples"'))
            self.assertLess(text.index('licensed-gallery.'), text.index('id="examples"'))
            self.assertLess(text.index('id="examples"'), text.index('id="showcase"'))
            self.assertIn('src="assets/brand/hero.png"', text)
            self.assertLess(text.index('assets/brand/hero.png'), text.index('# Awesome'))
            opening = text.split('<a id="showcase">')[0]
            self.assertNotIn('/media/01-gif.gif', opening)
            self.assertNotIn('ailingqu', opening)
            for row in source_spotlights()['cases']:
                self.assertIn(f'src="{row["image_path"]}"', opening)
                self.assertIn(row['prompt_url'], opening)
                self.assertIn(row['source_code_url'], opening)
                self.assertIn(row['locales'][lang]['alt'], opening)
            self.assertIn('Claude Opus 5.5', opening)
            self.assertIn('3,434', opening)
            self.assertLess(text.index('id="showcase"'), text.index('id="how-to-use"'))
            actual = set(re.findall(r'<a id="([^"]+)"', text))
            if expected is None:
                expected = actual
            self.assertEqual(actual, expected, lang)
            self.assertIn(str(self.catalog['meta']['counts']['main_collected']), text)
            self.assertIn(f'docs/catalog.{lang}.md', text)
            for locale in LOCALES:
                self.assertIn(readme_path(locale).name, text)

    def test_featured_examples_match_selection_and_five_dated_posts(self):
        selection = json.loads((ROOT / 'data/readme-model-tables.json').read_text())
        featured_n = sum(len(entries) for entries in selection['families'].values())
        for lang in LOCALES:
            family = family_sections(self.catalog, lang)
            self.assertEqual(family.count('docs/translations/'), featured_n)
            for family_id in HOMEPAGE_FAMILIES:
                self.assertIn(f'id="{family_id}"', family)
                self.assertIn(f'catalog.{lang}.md#{family_id}', family)
            latest = latest_section(self.rows, lang)
            dates = re.findall(r'^- \*\*(\d{4}-\d{2}-\d{2})', latest, re.M)
            self.assertEqual(len(dates), 5)
            self.assertEqual(dates, sorted(dates, reverse=True))
            self.assertEqual(latest.count('docs/translations/'), 5)

    def test_table_selections_are_distinct_source_matched_and_localized(self):
        selection = json.loads((ROOT / 'data/readme-model-tables.json').read_text())
        self.assertEqual(set(selection['families']), set(HOMEPAGE_FAMILIES))
        ids = []
        for fam, entries in selection['families'].items():
            if fam == 'mistral':
                self.assertEqual(len(entries), 1, 'Do not invent extra Mistral featured rows')
            else:
                self.assertEqual(len(entries), 3)
            by_id = {r['id']: r for r in self.catalog['collected_by_family'][fam]}
            for item in entries:
                row = by_id[item['case_id']]
                ids.append(row['id'])
                self.assertEqual(item['source_url'], row['source_url'])
                for lang in LOCALES:
                    for field in ('title', 'pipeline'):
                        self.assertTrue(row['translations'][lang][field].strip())
        self.assertEqual(len(ids), len(set(ids)))
        extras = json.loads((ROOT / 'data/readme-supplemental-previews.json').read_text())['cases']
        covers = json.loads((ROOT / 'data/showcase-covers.json').read_text())['cases']
        self.assertTrue(covers)
        self.assertTrue(all(row.get('publication_basis') == 'none' for row in covers.values()))
        self.assertTrue(all(row.get('display') == 'source_link_only' for row in covers.values()))
        self.assertTrue(all(not row.get('embed_on') for row in covers.values()))
        for lang in LOCALES:
            output = family_sections(self.catalog, lang)
            self.assertEqual(output.count('<table'), len(HOMEPAGE_FAMILIES))
            self.assertEqual(output.count('</th>'), 3 * len(HOMEPAGE_FAMILIES))
            featured_n = sum(len(entries) for entries in selection['families'].values())
            self.assertEqual(output.count('<td>'), (featured_n + len(extras)) * 3)
            self.assertEqual(output.count('<tr><td>'), featured_n + len(extras))
            self.assertEqual(output.count('</table>'), len(HOMEPAGE_FAMILIES))
            from readme_presentation import ATLAS_HEADERS
            image, project, what = ATLAS_HEADERS[lang]
            self.assertIn(f'>{image}</th>', output)
            self.assertIn(f'>{project}</th>', output)
            self.assertIn(f'>{what}</th>', output)
            self.assertNotIn('Image source', output)
            self.assertNotIn('图片来源', output)
            # Licensed supplemental stills plus owner-authorized main-catalog stills.
            # Official identification stills stay source-linked.
            featured_imgs = 0
            for fam, entries in selection['families'].items():
                by_id = {r['id']: r for r in self.catalog['collected_by_family'][fam]}
                for item in entries:
                    from readme_presentation import public_still_path
                    if public_still_path(by_id[item['case_id']]):
                        featured_imgs += 1
            self.assertEqual(output.count('<img'), len(extras) + featured_imgs)
            self.assertNotIn('<img src="https://', output)
            for cover in covers.values():
                self.assertNotIn(cover['src'], output)
            pending = {
                'en': 'Preview permission pending',
                'zh-CN': '预览转载授权待核实',
                'zh-TW': '預覽轉載授權待核實',
                'ja': '画像の掲載許諾は未確認',
                'ko': '미리보기 재게시 허가 확인 대기',
            }[lang]
            self.assertIn(pending, output)
            self.assertNotIn('<video', output)
            self.assertNotIn('assets/brand', output)

    def test_supplemental_previews_have_exact_grants_and_localized_fields(self):
        import hashlib
        from media_policy import is_public_asset
        path = ROOT / 'data/readme-supplemental-previews.json'
        self.assertTrue(path.exists(), 'New licensed examples need source-bound metadata')
        rows = json.loads(path.read_text())['cases']
        self.assertTrue(rows)
        self.assertEqual(len({r['image_sha256'] for r in rows}), len(rows))
        for row in rows:
            self.assertEqual(row['catalog_membership'], 'separate_source_spotlight')
            self.assertTrue(is_public_asset(row['image_path']))
            self.assertEqual(hashlib.sha256((ROOT / row['image_path']).read_bytes()).hexdigest(), row['image_sha256'])
            self.assertNotIn(row['id'], {r['id'] for r in self.rows})
            for lang in LOCALES:
                for field in ('title', 'summary', 'alt'):
                    self.assertTrue(row['locales'][lang][field].strip())
                output = family_sections(self.catalog, lang)
                self.assertIn(f'src="{row["image_path"]}"', output)
                self.assertIn(row['license_url'], output)

    def test_editorial_priorities_and_unknown_popularity_are_explicit(self):
        self.assertEqual(len(HOMEPAGE_FAMILIES), len(set(HOMEPAGE_FAMILIES)))
        self.assertEqual(VERSION_ORDER['claude'][0], 'claude-opus-5.6')
        self.assertEqual(VERSION_ORDER['gemini'], ('gemini-helium', 'gemini-4-carbon', 'gemini-4-argon'))
        self.assertEqual(VERSION_ORDER['gpt-code'], ('gpt-6.3-astra', 'gpt-6.2-sol', 'gpt-6.1-sol'))
        self.assertEqual(VERSION_ORDER['qwen'], ('qwen4-35b-a3b', 'qwen4-max-preview', 'qwen4-preview', 'qwen3.8-27b'))
        self.assertEqual(VERSION_ORDER['gemma'], ('medgemma-2',))
        self.assertEqual(VERSION_ORDER['minimax'], ('minimax-m4',))
        self.assertEqual(VERSION_ORDER['amazon'], ('amazon-ergo',))
        self.assertEqual(VERSION_ORDER['mistral'], ('mistral-5-flash',))
        self.assertTrue(_full_day(DISCOVERY_ORDER['meta']['reviewed_at']))
        self.assertTrue(DISCOVERY_ORDER['meta']['reason'])
        heat = DISCOVERY_ORDER['popularity']
        self.assertEqual(heat['status'], 'not_collected', 'Implement and test comparable popularity sorting before enabling it')
        for field in ('metric', 'source', 'observed_at', 'window'):
            self.assertIsNone(heat[field], field)
        for lang in LOCALES:
            output = family_sections(self.catalog, lang)
            qwen = output.split('<a id="qwen"></a>', 1)[1].split('<a id="deepseek"></a>', 1)[0]
            self.assertIn('x-leo114119-qwen4max-wukong-plane', qwen)
            self.assertIn('official-qwen4-35b-a3b-model-card', qwen)
            gemma = output.split('<a id="gemma"></a>', 1)[1].split('<a id="minimax"></a>', 1)[0]
            self.assertIn('official-medgemma-2-google-blog', gemma)
            minimax = output.split('<a id="minimax"></a>', 1)[1].split('<a id="amazon"></a>', 1)[0]
            self.assertIn('official-minimax-m4-turing-code-war', minimax)
            amazon = output.split('<a id="amazon"></a>', 1)[1].split('<a id="mistral"></a>', 1)[0]
            self.assertIn('official-amazon-ergo-chess', amazon)
            self.assertIn('x-fatalexit-mistral5flash-steampunk-airship', output.split('<a id="mistral"></a>', 1)[1])
            self.assertIn(DISCOVERY_ORDER['meta']['reviewed_at'], latest_section(self.rows, lang))
            sol = output.split('<a id="gpt-code"></a>', 1)[1].split('<a id="grok"></a>', 1)[0]
            self.assertIn("x-cfenghub-gpt62sol-colosseum", sol)
            self.assertIn('GPT-6.2 Sol', sol)
            self.assertIn('GPT-6.3 Astra', sol)
            latest = latest_section(self.rows, lang)
            self.assertIn("2026-12-28", latest)
            self.assertIn("GPT-6.3 Astra", latest)

    def test_date_order_is_valid_and_deterministic(self):
        for bad in ('', '2026-11', '2026-02-30', '2026-13-01', 'tomorrow'):
            self.assertFalse(_full_day(bad), bad)
        rows = [{'id': 'a', 'date': ''}, {'id': 'b', 'date': '2026-11'}, {'id': 'c', 'date': '2026-11-10'}, {'id': 'd', 'date': '2026-11-11'}, {'id': 'e', 'date': '2026-11-11'}]
        self.assertEqual([r['id'] for r in _date_desc(rows)], ['e','d','c','a','b'])
        self.assertEqual(_date_desc(rows), _date_desc(list(reversed(rows))))

    def test_spotlight_frames_are_real_licensed_and_not_catalog_duplicates(self):
        import hashlib
        from PIL import Image
        from media_policy import grants
        data = source_spotlights()
        self.assertEqual(data['source_project_count'], 1)
        self.assertEqual(data['popularity']['scope'], 'repository')
        self.assertEqual(len(data['cases']), 2)
        self.assertTrue(data['popularity']['observed_at'].endswith('Z'))
        self.assertEqual(len({r['image_sha256'] for r in data['cases']}), 2)
        for row in data['cases']:
            self.assertNotIn(row['id'], {r['id'] for r in self.rows})
            self.assertEqual(row['catalog_membership'], 'separate_source_spotlight')
            grant = grants()[row['image_path']]
            self.assertEqual(grant['sha256'], row['image_sha256'])
            self.assertEqual(hashlib.sha256((ROOT/row['image_path']).read_bytes()).hexdigest(), row['image_sha256'])
            self.assertIn(row['source_revision'], row['image_source_url'])
            self.assertIn(row['source_revision'], row['license_evidence_url'])
            self.assertIn('Copyright (c) 2026 Vincentwei1021', (ROOT/row['local_license_path']).read_text())
            with Image.open(ROOT/row['image_path']) as im:
                self.assertEqual(im.size, (1920, 1080))
                im.verify()

    def test_full_catalog_preserves_every_main_case_and_version(self):
        from readme_presentation import ATLAS_HEADERS
        for lang in LOCALES:
            text = (ROOT / f'docs/catalog.{lang}.md').read_text()
            image, project, what = ATLAS_HEADERS[lang]
            self.assertIn(f'>{image}</th>', text)
            self.assertIn(f'>{project}</th>', text)
            self.assertIn(f'>{what}</th>', text)
            self.assertNotIn('<img src="https://', text)
            public_n = sum(1 for row in self.rows if row.get('thumb'))
            self.assertEqual(text.count('<img'), public_n, 'Main catalog Image cells embed granted stills only')
            self.assertGreater(public_n, 160)
            for row in self.rows:
                if row.get('thumb'):
                    self.assertIn(f'<img src="../{row["thumb"]}"', text.replace('\\', '/'))
            for row in self.rows:
                self.assertIn(row['source_url'], text, (lang, row['id']))
                self.assertIn(f"translations/{row['id']}.md#{lang.lower()}", text, (lang, row['id']))
            for family_id in HOMEPAGE_FAMILIES:
                self.assertIn(f'id="{family_id}"', text)
                for version in VERSION_ORDER[family_id]:
                    self.assertIn(f'id="{version_anchor(version)}"', text)
            gpt_archive = (ROOT / 'collections/gpt-image-gifs/README.md').read_text()
            self.assertIn('ailingqu', gpt_archive)

    def test_gpt_image_atlas_embeds_only_granted_ailingqu_stills(self):
        from media_policy import is_public_asset
        from readme_presentation import ATLAS_HEADERS
        ailingqu = (
            'ailingqu-jelly-bear-wobble',
            'ailingqu-flower-macro-flash',
            'ailingqu-cat-brand-reel',
            'ailingqu-window-day-to-night',
            'ailingqu-glass-butterfly',
            'ailingqu-ink-wash-horse',
            'ailingqu-pixel-slime-boss',
            'ailingqu-ai-typing-indicator',
        )
        for name in ('README.md', 'README.zh-CN.md'):
            path = ROOT / 'collections/gpt-image-gifs' / name
            text = path.read_text()
            lang = 'en' if name == 'README.md' else 'zh-CN'
            image, project, what = ATLAS_HEADERS[lang]
            self.assertIn(f'>{image}</th>', text)
            self.assertIn(f'>{project}</th>', text)
            self.assertIn(f'>{what}</th>', text)
            self.assertNotIn('<img src="https://', text)
            atlas_imgs = [line for line in text.splitlines() if line.startswith('<tr><td>') and '<img' in line]
            self.assertEqual(len(atlas_imgs), 8, name)
            for cid in ailingqu:
                self.assertIn(f'<code>{cid}</code>', text)
                self.assertTrue(any(cid in line and '<img' in line for line in atlas_imgs), cid)
            for src in re.findall(r'<img src="([^"]+)"', text):
                target = (path.parent / src).resolve()
                self.assertTrue(target.is_file(), src)
                rel = target.relative_to(ROOT).as_posix()
                self.assertTrue(is_public_asset(rel), rel)

    def test_public_still_path_requires_an_exact_grant(self):
        from readme_presentation import public_still_path
        self.assertEqual(public_still_path({'thumb': 'assets/thumbs/x-gorden-sun-rice-gif.jpg'}), '')
        self.assertEqual(
            public_still_path({'thumb': 'assets/thumbs/x-anshu4321-fable52-indiranagar-1.jpg'}),
            '',
        )
        self.assertEqual(
            public_still_path({'thumb': 'assets/thumbs/x-qroonjha-fable52-501697.jpg'}),
            '',
        )
        self.assertEqual(
            public_still_path({'thumb': 'assets/thumbs/x-itspsneha-fable52-clip.jpg'}),
            'assets/thumbs/x-itspsneha-fable52-clip.jpg',
        )
        granted = public_still_path({'thumb': 'assets/thumbs/ailingqu-jelly-bear-wobble.jpg'})
        self.assertEqual(granted, 'assets/thumbs/ailingqu-jelly-bear-wobble.jpg')

    def test_missing_thumbnails_inventory_separates_no_url_from_ungranted(self):
        text = (ROOT / 'docs/missing-thumbnails.md').read_text()
        self.assertIn('没有代表图 6 条', text)
        self.assertIn('主表公开缩略图 168 条', text)
        self.assertIn('GPT Image 子项目获准嵌入缩略图 8 条', text)
        self.assertIn('官方识别图', text)
        self.assertIn('共用启动图', text)
        for cid in (
            'x-itspsneha-fable52-clip',
            'x-tokifyi-fable52-clip',
        ):
            self.assertNotIn(f'## `{cid}`', text)
            self.assertNotIn(f'`{cid}` ·', text)
        for cid in (
            'x-petergyang-fable52-fable-opus',
            'x-emollick-fable52-prebid-brief',
            'x-claudeai-fable52-825293',
            'x-clairevo-fable52-chatprd',
            'x-felixrieseberg-fable52-three-games-saltline-tidew',
            'x-miaai-lab-fable52-76-html',
        ):
            self.assertIn(f'## `{cid}`', text)
        exclusions = json.loads((ROOT / 'data/main-catalog-preview-exclusions.json').read_text())['cases']
        for item in exclusions:
            self.assertIn(f"`{item['id']}`", text)
            self.assertFalse(any(row['id'] == item['id'] and row.get('thumb') for row in self.rows), item['id'])

    def test_owner_authorization_is_main_catalog_only(self):
        from media_policy import grants
        rights = json.loads((ROOT / 'data/public-media-rights.json').read_text())
        self.assertEqual(rights['owner_authorization']['date'], '2026-12-05')
        self.assertIn('补吧', rights['owner_authorization']['owner_note'])
        granted_thumbs = {path for path in grants() if path.startswith('assets/thumbs/x-') or path.startswith('assets/thumbs/web-')}
        gpt_ids = {row['id'] for row in self.catalog.get('collected_x_author_claim') or []}
        gpt_ids |= {row['id'] for row in self.catalog.get('collected_web_gif') or []}
        gpt_ids |= {row['id'] for row in self.catalog.get('collected_already_in_repo') or []}
        gpt_ids |= {row['id'] for row in self.catalog.get('collected_game_author_claim') or []}
        for path in granted_thumbs:
            stem = Path(path).stem
            self.assertNotIn(stem, gpt_ids, path)
            self.assertNotIn('ailingqu', path)
        self.assertEqual(sum(1 for row in self.rows if row.get('thumb')), 168)
        self.assertEqual(sum(1 for row in (self.catalog.get('collected_by_family') or {}).get('gpt-image') or [] if row.get('thumb')), 8)

    def test_all_landing_page_links_and_fragments_resolve(self):
        for lang in LOCALES:
            path = readme_path(lang)
            text = path.read_text()
            urls = re.findall(r'\[[^\]]*\]\(([^)]+)\)', text) + re.findall(r'(?:href|src)="([^"]+)"', text)
            for url in urls:
                parts = urlsplit(url)
                if parts.scheme or parts.netloc:
                    continue
                target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
                self.assertTrue(target.exists(), (lang, url))
                if parts.fragment and target.suffix == '.md':
                    self.assertIn(unquote(parts.fragment), anchors(target.read_text()), (lang, url))


class WorkTypeEvidenceTests(unittest.TestCase):
    """Reviewed gameplay stays discoverable without matching every 'game' word."""

    GAME_IDS = (
        'x-evanmilenko-fable52-dragon-game',
        'x-deryatr-gemini-carbon-theme-park',
        'x-kieranklaassen-fable52-first-crush',
        'x-felixrieseberg-fable52-352596',
        'x-theo-fable52-fishslop-fable-opus',
        'x-hammermt-fable52-vibe-check-delivery',
        'x-mattshumer-fable52-mirror-earth',
        'x-felixrieseberg-fable52-three-games-saltline-tidew',
        'x-higgsfield-ai-fable52-vowlorn-rpg',
        'x-sholtodouglas-fable52-fps',
        'x-nexuslab-grok47-vs-opus55-ski',
        'x-boxwrenchx-qwen4-35b-crystal-pass',
        'x-cranefomo-minimax-m4-last-sleigh',
        'x-tokengremlin-gpt63astra-vespers-requiem',
        'x-viktorkav-gpt63astra-uno-mille',
        'x-k2sbhai-minimax-m4-sky-islands',
        'x-mattshumer-gpt63astra-aftershock',
        'x-cfenghub-minimax-m4-celluloid-racer',
        'x-kenneth-lou-gpt63astra-starship-catch',
        'x-mohammedashraf-gpt63astra-creature-breeding',
        'x-khezx9-gemini-helium-backrooms',
        'x-zach0028-qwen4-35b-minecraft-oneshot',
    )

    @classmethod
    def setUpClass(cls):
        cls.source_rows = json.loads((ROOT / 'playbooks/research/frontier-models-inventory.json').read_text())['cases']
        cls.by_id = {row['id']: row for row in cls.source_rows}

    def test_reviewed_games_reach_the_type_navigation_in_every_locale(self):
        for cid in self.GAME_IDS:
            with self.subTest(case=cid):
                self.assertEqual(work_type_of(self.by_id[cid]), 'minigame')
        rows = [dict(row, work_type=work_type_of(row)) for row in self.source_rows]
        for lang in LOCALES:
            self.assertIn('](docs/showcase-index.md#minigame) · **22**', type_sections(rows, lang))

    def test_type_overrides_are_unique_and_bound_to_reviewed_source_fields(self):
        path = ROOT / 'data/work-type-overrides.json'
        self.assertTrue(path.exists(), 'Game type overrides need a reviewable evidence manifest')
        data = json.loads(path.read_text())
        entries = data['cases']
        self.assertEqual(len(entries), len({row['case_id'] for row in entries}))
        self.assertEqual({row['case_id'] for row in entries}, set(self.GAME_IDS))
        for entry in entries:
            source = self.by_id[entry['case_id']]
            for field in ('source_url', 'title', 'pipeline'):
                self.assertEqual(entry[field], source[field], (entry['case_id'], field))
            self.assertIn(entry['work_type'], TYPE_ORDER)
            self.assertEqual(entry['evidence_status'], 'source_reported_not_playtested')
            self.assertTrue(entry['reason'].strip())
            self.assertIsNotNone(datetime.fromisoformat(entry['reviewed_at'].replace('Z', '+00:00')).tzinfo)

    def test_changed_source_identity_or_description_requires_type_rereview(self):
        source = self.by_id['x-evanmilenko-fable52-dragon-game']
        for field in ('source_url', 'title', 'pipeline'):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, 'Stale work-type evidence'):
                work_type_of(dict(source, **{field: 'changed source material'}))

    def test_unreviewed_keyword_matches_do_not_become_games(self):
        examples = (
            ({'id': 'unreviewed', 'title': 'Game logo', 'media_kind': 'png'}, 'image'),
            ({'id': 'unreviewed', 'title': '60fps motion video', 'media_kind': 'video'}, 'animation'),
            ({'id': 'unreviewed', 'title': 'Three.js game-like scene', 'media_kind': 'mp4'}, 'html-3d'),
        )
        for row, expected in examples:
            self.assertEqual(work_type_of(row), expected)

    def test_sorting_evidence_does_not_turn_unknown_heat_into_zero(self):
        self.assertIn('ordering_evidence', DISCOVERY_ORDER)
        required = {'topic_id', 'priority_basis', 'source', 'observed_at', 'window', 'metric', 'value',
                    'heat_status', 'group_order', 'confidence', 'reason', 'tie_break'}
        for scope, entry in DISCOVERY_ORDER['ordering_evidence'].items():
            self.assertTrue(required <= entry.keys(), scope)
            self.assertEqual(entry['priority_basis'], 'editorial_priority', scope)
            self.assertEqual(entry['heat_status'], 'unknown', scope)
            for field in ('window', 'metric', 'value'):
                self.assertIsNone(entry[field], (scope, field))
            self.assertIsNotNone(datetime.fromisoformat(entry['observed_at'].replace('Z', '+00:00')).tzinfo)
            for source in entry['source']:
                self.assertTrue((ROOT / source).is_file(), (scope, source))
            for field in ('group_order', 'confidence', 'reason', 'tie_break'):
                self.assertTrue(entry[field].strip(), (scope, field))


if __name__ == '__main__':
    unittest.main()
