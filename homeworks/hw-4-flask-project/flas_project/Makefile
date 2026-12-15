PYTHON := venv/Scripts/python.exe
PIP := venv/Scripts/pip.exe
TESTS := venv/bin/pytest -v ./test_controllers.py

clear:
	rdmir /s /q venv

venv: 
	python -m venv venv

install_requirements:
	${PIP} install -r requirements.txt

run:
	${PYTHON} server.py

test:
	${TESTS}
