REPO := spartan-taiphan/technical-presentations
PORT := 8011

.PHONY: serve check deploy

# open http://localhost:$(PORT) after this
serve:
	python3 -m http.server $(PORT) --directory site

check:
	python3 tools/check_slides.py

# start a fresh "Deploy presentations" run on main (don't re-run an old run: it fails with duplicate artifacts)
deploy:
	gh workflow run pages.yml -R $(REPO) --ref main
	@echo "Started. Follow it with: gh run watch -R $(REPO)"
