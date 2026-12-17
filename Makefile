.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1282 demo
grafico:
	./bin/ara1282 grafico assets/grafico.svg
serve:
	./bin/ara1282 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1282 grafico /tmp/ara1282-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1282-grafico-check.svg
	./bin/ara1282 demo > /dev/null
	./bin/ara1282 panel exemplo/reunioes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
