# (C) Albert Mietus, 2026. Part of Castle/CCastle project

DoH DOH Dot-On-Horizon:
	pytest --runxfail --capture=no  ${_DOH}
DoH-info DOH-info:
	pytest --runxfail --log-cli-level=INFO  ${_DOH}
DoH-ds DOH-ds DOH-debug DoH-debug:
	pytest --runxfail  -rxXsfE  --log-cli-level=DEBUG -s  ${_DOH}
