# Seonghyun Yang — Academic website

A personal academic website based on the original [AcademicPages](https://github.com/academicpages/academicpages.github.io) Jekyll template (MIT license, retained in LICENSE), a fork of Minimal Mistakes. The concise academic homepage includes working papers and presentations drawn from Markdown collections. CV is the only separate navigation tab. The content is based on CV_Yang_2026-12.pdf; the CV PDF is copied unchanged.

## Preview locally

Install Ruby 3.3, Bundler, and the dependencies in Gemfile.

```sh
bundle install
bundle exec jekyll serve --url http://localhost:4000
```

Open http://localhost:4000. To validate production output:

```sh
JEKYLL_ENV=production bundle exec jekyll build
python3 tests/check_site.py _site
```

## Content maintenance

- Biography, position, education, honors, and homepage structure: `_pages/about.md`.
- Research papers: one Markdown file per paper in `_publications/`. Set category to published, working, or progress; provide title, authors, status and order; add an abstract or approved public links only when available. Empty categories are hidden.
- Detailed research experience and projects: the downloadable CV.
- Conference presentations: one Markdown file per event in `_talks/`; maintain order (1 is newest), display_date, location, and optional presentation type/title/slides link. Use year only if exact date is unknown.
- CV: replace `files/CV.pdf` with a privacy-reviewed public PDF; change the date in `_pages/cv.md`.
- Sidebar: `_config.yml` author fields. Add an approved photograph at `images/profile.jpg` and set avatar to profile.jpg. Blank fields remain hidden. Restart Jekyll after config changes.
- Navigation: `_data/navigation.yml`.
- No manuscript PDFs or slides are included.

## Deployment

The public repository is `seonghyun-yang/seonghyun-yang.github.io`. Changes to main trigger Deploy Academic Pages. In Settings > Pages > Build and deployment, GitHub Actions is the publishing source. Visit https://seonghyun-yang.github.io/.

The existing theme's JavaScript bundle is included. If the underlying JavaScript is ever edited, regenerate it with:
```sh
cat assets/js/plugins/jquery.greedy-navigation.js assets/js/_main.js assets/js/theme.js > assets/js/main.min.js
```
Normal content updates do not require this step.
