.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1302 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1302 demo
grafico:
	./bin/ara1302 grafico assets/grafico.svg
serve:
	./bin/ara1302 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1302 grafico /tmp/ara1302-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1302-grafico-check.svg
	./bin/ara1302 demo > /dev/null
	./bin/ara1302 audit exemplo/registros.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
