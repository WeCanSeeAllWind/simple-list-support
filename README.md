# Simple List support pages

GitHub Pages URL: https://wecanseeallwind.github.io/simple-list-support/

Support content is available in Korean (`ko`), English (`en`, at the site root), Japanese (`ja`), German (`de`), French (`fr`), Spanish (`es`), Italian (`it`), Dutch (`nl`), Polish (`pl`) and Portuguese for Portugal (`pt-PT`).

Edit `content/<language>.json`, then regenerate the static HTML:

```sh
python3 scripts/build_support.py
python3 scripts/build_support.py --check
python3 scripts/validate_support.py
```

Optionally compare coverage with a local Simple List app checkout:

```sh
python3 scripts/validate_support.py --app-root /path/to/myhome
```

The language picker uses a native select with 16px text and a minimum 44px control height. Selecting a language navigates to its static support page. Browser history restores the selected value to the document’s language. No preference or account data is stored. With JavaScript disabled, real language links remain available in the header.

The seven added languages link to the unchanged English privacy policy and label that link as English. Existing Korean and Japanese privacy routes remain unchanged. The generator writes support HTML only; privacy documents, invitation handling and Simple Keyboard are outside its scope.

For a local preview, run a static HTTP server from the repository. To mirror the production path exactly, serve a parent directory containing this checkout as `simple-list-support`, then open `/simple-list-support/`. The validator accepts `--preview-url http://127.0.0.1:PORT/simple-list-support/` to check linked files over HTTP.

See [VALIDATION.md](VALIDATION.md) for the initial local review and [the final localization and policy review](validation/2026-12-04-review.md) for the publication candidate. Publication was authorized on 4 December 2026 after this additional review. The original GitHub Pages URL and hosting configuration are retained.

The [10 December copy audit](validation/2026-12-10-review.md) records the subsequent review of all ten languages and 22 wording improvements. Privacy policy bodies and app functionality remain unchanged.
