PY ?= python3
.PHONY: verify tables figures test pipeline all
all: test verify tables figures
test:      ; $(PY) -m pytest tests -q
verify:    ; $(PY) scripts/verify_numbers.py
tables:    ; $(PY) scripts/make_paper_tables.py --out results/paper_assets
figures:   ; $(PY) scripts/make_paper_figures.py --out results/paper_assets
pipeline:  ; sh scripts/run_pipeline.sh
