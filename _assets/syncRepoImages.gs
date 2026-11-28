/**
 * 언어별 이미지 자동 채우기 (이미지 저장소 → "이미지 매핑" 탭)
 * 번역 Apps Script 프로젝트에 붙여두고 계속 쓰는 함수예요.
 *
 * 사용법 (아래 runSync 안의 줄만 바꿔서 runSync 실행)
 *   syncRepoImages('product-management', [10]);
 *     - 첫 번째: 가이드 주소 끝부분 (docs.sauce.im/docs/ 뒤)
 *     - 두 번째: 번역 화면에서 숨길 이미지 번호 (없으면 [] 또는 생략)
 *
 * 하는 일
 *   1) 가이드 페이지에서 본문 이미지 순서를 읽어요 (1, 2, 3 …)
 *   2) 저장소에 <페이지>/en/01.png, <페이지>/ja/01.png 처럼 파일이 있으면
 *      그 주소를 해당 원본 행의 영어·일본어 칸에 넣어요
 *   3) 숨길 번호는 영어·일본어 칸에 hide 를 넣어요
 *   4) 저장소에 파일이 없는 번호는 기존 칸을 그대로 둬요
 *
 * 주의: 저장소에 Push 한 뒤에 실행하세요. (Push 전에 실행하면 "없음"으로 처리돼요)
 */
const IMG_REPO_BASE = 'https://cdn.jsdelivr.net/gh/CSMGUIDE/sauce-guide-multilanguage-images@main/';
const IMG_REPO_LANGS = ['en', 'ja'];

function runSync() {
  syncRepoImages('product-management', [10]);
}

function syncRepoImages(slug, hideNums) {
  hideNums = hideNums || [];
  const pageUrl = 'https://docs.sauce.im/docs/' + slug;

  // 1) 페이지 본문 이미지 순서 읽기 (로고·파비콘 제외, 본문 이미지는 class="img ..." )
  const html = UrlFetchApp.fetch(pageUrl, { muteHttpExceptions: true }).getContentText();
  const srcs = [];
  (html.match(/<img\b[^>]*>/gi) || []).forEach(tag => {
    const cls = (tag.match(/class="([^"]*)"/) || [])[1] || '';
    const src = (tag.match(/src="([^"]+)"/) || [])[1] || '';
    if (!/(^|\s)img(\s|$)/.test(cls) || /rm-Logo/.test(cls)) return;
    if (src.indexOf('https://files.readme.io/') !== 0) return;
    const n = normalizeImageUrl_(src);
    if (srcs.indexOf(n) < 0) srcs.push(n);
  });
  if (!srcs.length) throw new Error('페이지에서 본문 이미지를 찾지 못했어요: ' + pageUrl);

  // 2) 저장소에 있는 파일 확인 (한꺼번에 요청)
  const pad = i => ('0' + i).slice(-2);
  const checks = [];
  srcs.forEach((src, i) => IMG_REPO_LANGS.forEach(lang => {
    checks.push({ idx: i, lang: lang, url: IMG_REPO_BASE + slug + '/' + lang + '/' + pad(i + 1) + '.png' });
  }));
  const res = UrlFetchApp.fetchAll(checks.map(c => ({ url: c.url, muteHttpExceptions: true })));
  checks.forEach((c, k) => { c.ok = res[k].getResponseCode() === 200; });

  // 3) 시트에 채우기
  const sheet = getImageSheet_();
  const last = sheet.getLastRow();
  const rows = last > 1 ? sheet.getRange(2, IMG_COLS.src, last - 1, 1).getValues().map(r => normalizeImageUrl_(r[0])) : [];
  const col = { en: IMG_COLS.en, ja: IMG_COLS.ja };
  const report = [];
  srcs.forEach((src, i) => {
    let r = rows.indexOf(src);
    if (r < 0) { // 아직 등록 안 된 원본이면 새 행 추가
      const row = new Array(IMG_HEADER.length).fill('');
      row[IMG_COLS.src - 1] = src;
      row[IMG_COLS.preview - 1] = '=IMAGE("' + src + '")';
      row[IMG_COLS.page - 1] = pageUrl;
      row[IMG_COLS.createdAt - 1] = new Date();
      sheet.appendRow(row);
      rows.push(src);
      r = rows.length - 1;
    }
    const line = [pad(i + 1)];
    IMG_REPO_LANGS.forEach(lang => {
      let v = null;
      if (hideNums.indexOf(i + 1) >= 0) v = 'hide';
      else if (checks.find(c => c.idx === i && c.lang === lang).ok) v = IMG_REPO_BASE + slug + '/' + lang + '/' + pad(i + 1) + '.png';
      if (v) sheet.getRange(r + 2, col[lang]).setValue(v);
      line.push(lang + ':' + (v === 'hide' ? 'hide' : v ? 'O' : '-'));
    });
    report.push(line.join(' '));
  });
  refreshImageCache();
  Logger.log(slug + ' 이미지 ' + srcs.length + '개 처리 (O=저장소 주소 입력, hide=숨김, -=저장소에 없음·기존 유지)\n' + report.join('\n'));
}
