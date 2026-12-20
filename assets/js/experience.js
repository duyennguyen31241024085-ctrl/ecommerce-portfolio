window.portfolioLanguage=document.documentElement.lang;
const translations={"Jan":"T1","Feb":"T2","Mar":"T3","Apr":"T4","May":"T5","Jun":"T6","Marketplace":"Sàn TMĐT","Social commerce":"Mạng xã hội","Website":"Website","Sessions":"Lượt truy cập","Conversion (%)":"Tỷ lệ chuyển đổi (%)","List price (VND)":"Giá niêm yết (VND)","Discount (%)":"Giảm giá (%)","Returns (%)":"Hoàn hàng (%)","Fee (%)":"Phí sàn (%)","COGS / completed order":"Giá vốn / đơn hoàn thành","Fulfillment / completed":"Chi phí xử lý / đơn hoàn thành","Reverse cost / return":"Chi phí xử lý / đơn hoàn","Ad spend (VND)":"Chi quảng cáo (VND)"};
window.portfolioTranslate=s=>window.portfolioLanguage==='vi'?(translations[s]||s):s;
const themeButton=document.getElementById('themeButton');
function setTheme(theme){document.documentElement.dataset.theme=theme;themeButton.setAttribute('aria-pressed',theme==='dark');try{localStorage.setItem('portfolio-theme',theme)}catch{}}
try{setTheme(localStorage.getItem('portfolio-theme')||'light')}catch{setTheme('light')}
themeButton.addEventListener('click',()=>setTheme(document.documentElement.dataset.theme==='dark'?'light':'dark'));

// A tiny placeholder image keeps the fallback free of broken-image requests.
const portrait=new Image();
portrait.alt='Nguyễn Phan Thùy Duyên';
portrait.className='hero-portrait';
portrait.addEventListener('load',()=>{if(portrait.naturalWidth>1&&portrait.naturalHeight>1){const art=document.querySelector('.hero-art');art.prepend(portrait);art.classList.add('has-portrait')}});
portrait.src='assets/profile/profile.jpg';

// Keep shared URLs clean without disrupting other query parameters or anchors.
try{
  const url=new URL(window.location.href);
  let changed=false;
  ['utm_source','source'].forEach(key=>{
    if(/^(chatgpt(?:\.com)?|openai)$/i.test(url.searchParams.get(key)||'')){
      url.searchParams.delete(key);changed=true;
    }
  });
  if(changed)history.replaceState(history.state,'',url.pathname+url.search+url.hash);
}catch{}
