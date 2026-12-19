install:
	pip install --upgrade pip &&\
		pip install -r requirements.txt
test:
	python -m pytest -s -vv test_*.py
#	python -m pytest -vv test_hello.py
#	python -m pytest -vv test_wikibot3.py

format:
	black *.py

lint:
	pylint --disable=R,C *.py

all: install format lint test
