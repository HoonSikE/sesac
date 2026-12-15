import sys
import requests

# Python 버전 확인 결과 3.14.10
print("Python Version:", sys.version)

# Python 인터프리터 경로 확인 ...../data-project/bin/python
print("Python Path:", sys.executable)
print("")

# requests version 확인
# Tip: [import 명.__version__]을 하면 웬만하면 버전이 나온다.
print("Reqeusts Version: ", requests.__version__)
print("Reqeusts File: ", requests.__file__)