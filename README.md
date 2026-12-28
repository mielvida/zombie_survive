# 최후의 생존자

Three.js(r128)로 만든 3D 좀비 서바이벌 게임. 빌드 없이 `index.html` 하나로 실행된다.

## 실행
```
python -m http.server 8765
```
브라우저에서 http://localhost:8765 접속 (파일을 직접 열어도 대부분 동작).

## 파일
- `index.html` — 게임 전체 (HTML/CSS/JS)
- `icons*.py` — 카드 그림(SVG) 생성 스크립트. `py icons3.py` 실행 시 `icons.js`, `defs.html` 생성 → index.html에 반영
