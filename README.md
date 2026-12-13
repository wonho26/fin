# 문자열 검색 성능 비교

같은 대문자 본문에서 패턴이 처음 나타나는 0 기반 위치를 찾는다. 없으면 -1이다.
세 검색 함수는 Python으로 구현했고 str.find는 정답 대조에만 사용한다.

## 실행
Python 3.12 권장. 테스트와 실험은 표준 라이브러리만 필요하다.
압축 해제 후 search.py가 있는 디렉터리의 터미널에서 실행한다.

    python run.py

Windows에서 python 대신 py, macOS/Linux에서는 python3을 사용할 수 있다.
검증에 assert를 사용하므로 -O 옵션은 쓰지 않는다. 실행하면 results/에 측정값과 로그를 새로 기록한다.
기존 데이터를 보존하려면 먼저 results/를 다른 위치에 복사한다. results/measurement.json은 보고서에 불러올 통합 데이터다. 새 결과와 실행 시간은 CPU 및 부하에 따라 다를 수 있다.

## 파일과 측정
- search.py: Naive, LPS 기반 KMP, 검증형 Rabin–Karp(256, 1000000007).
- test_search.py: 작은 이진 문자열 전수 대조, 중첩 패턴, 비교 횟수, 의도적인 해시 충돌(mod=2).
- experiment.py: inputs()가 입력을 생성한다. n=1000/10000/100000, m=8/32/128.
  R4와 R26은 각 조건마다 Random(seed)를 초기화하고 choices로 본문, 패턴 순서로 생성한다(0~4).
  Fail은 A만 n개, End는 마지막만 B. 두 경우 모두 패턴은 A가 m-1개이고 마지막은 B다. seed=-1은 난수 미사용.
- results/raw.csv: 108개 입력 × 3개 방식. index는 정답, ns1~ns7은 준비 실행 1회 이후의 시간(ns).
  각 회차에서 첫 순서를 순환한다. median_ms는 7회 중앙값이다. 전처리를 포함하고 데이터 생성과 검산은 제외한다.
  별도의 계측 실행에서 Char가 문자 비교만 센다. search는 검색 비교, prep은 KMP 전처리 비교다.
  hits와 collisions는 해시 일치와 그중 실제로 다른 구간 수다. 해시 연산은 문자 비교가 아니다.
- results/summary.csv: ms는 입력별 중앙값의 중앙값, low/high는 그 최솟값과 최댓값이다.
  나머지 횟수도 각 열의 중앙값이다. environment.json은 측정 환경, run.txt는 실행 로그다.
- 그림을 다시 만들려면 선택적으로 python -m pip install matplotlib 후 python plots.py results 을 실행한다.
  그림 파일은 results/에 생성된다. 보고서용 그래프는 통합 데이터로 별도 생성한다.

## 참고 및 작성 지원
Sedgewick & Wayne, Algorithms 4/e §5.3 https://algs4.cs.princeton.edu/53substring/
Knuth, Morris & Pratt (1977), https://doi.org/10.1137/0206024
Karp & Rabin (1987), https://doi.org/10.1147/rd.312.0249
ChatGPT를 이용해 검색 함수, 데이터 생성, 계측, 테스트, 그래프 및 설명을 작성했다.
외부 구현을 복사하지 않았으며, 검색 시간에 포함되는 코드는 search.py에서 확인할 수 있다.
