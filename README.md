# sauce-guide-multilanguage-images

docs.sauce.im 가이드의 **언어별(영어·일본어) 이미지** 저장소예요.
번역 위젯이 "이미지 매핑" 시트에 적힌 주소로 이미지를 바꿔 보여줘요.

## 폴더 규칙

```
<가이드 페이지 주소의 마지막 부분>/<언어>/<페이지 안 이미지 순서 2자리>.png
```

- 예: `product-management/en/01.png` → https://docs.sauce.im/docs/product-management 의 첫 번째 이미지(영어)
- 언어: `en` 영어, `ja` 일본어
- 번호는 페이지 위에서부터 이미지 순서예요. 교체하지 않는 이미지는 파일이 없어요(시트에 `hide` 또는 빈칸).

## 이미지 주소

```
https://cdn.jsdelivr.net/gh/CSMGUIDE/sauce-guide-multilanguage-images@main/<폴더>/<언어>/<번호>.png
```

## 이미지를 고칠 때

같은 이름으로 덮어쓰고 Commit → Push 하면 주소는 그대로예요(시트 수정 불필요).
CDN이 이전 이미지를 잠시 기억할 수 있어서, 바로 반영하려면 아래 주소를 브라우저로 한 번 열어주세요.

```
https://purge.jsdelivr.net/gh/CSMGUIDE/sauce-guide-multilanguage-images@main/<폴더>/<언어>/<번호>.png
```
