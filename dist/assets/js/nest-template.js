/* Nest interactions for the purchased template layout. No demo product data. */
(() => {
  'use strict';
  const items = Array.isArray(window.NEST_ITEMS) ? window.NEST_ITEMS : [];
  const byId = new Map(items.map(item => [item.id, item]));
  const keyFav = 'nest-favorites-v1';
  const keyCart = 'nest-cart-v1';
  let closeShopFilters = () => {};
  let closeMobileMenu = () => {};
  const load = (key, fallback) => {
    try { return JSON.parse(localStorage.getItem(key)) || fallback; } catch { return fallback; }
  };
  let favorites = new Set(load(keyFav, []).filter(id => byId.has(id)));
  let cart = load(keyCart, {});
  cart = Object.fromEntries(Object.entries(cart).filter(([id, qty]) => byId.has(id) && Number.isInteger(qty) && qty > 0));
  const save = () => {
    try { localStorage.setItem(keyFav, JSON.stringify([...favorites])); localStorage.setItem(keyCart, JSON.stringify(cart)); } catch {}
  };
  const prefix = document.body.dataset.page.startsWith('pieces/') ? '../' : '';
  const cartDrawer = document.querySelector('#nest-cart-drawer');
  const setCartOpen = open => { cartDrawer?.setAttribute('aria-hidden', String(!open)); document.body.classList.toggle('nest-cart-open', open); };
  const addText = (parent, tag, className, value) => {
    const node = document.createElement(tag); if (className) node.className = className; node.textContent = value; parent.append(node); return node;
  };
  const buildCartRows = container => {
    if (!container) return;
    container.replaceChildren();
    const entries = Object.entries(cart);
    if (!entries.length) { addText(container, 'p', 'nest-cart-empty', 'Your cart is empty. Explore the collection to add pieces for a quote.'); return; }
    entries.forEach(([id, qty]) => {
      const item = byId.get(id); if (!item) return;
      const row = document.createElement('article'); row.className = 'nest-cart-row';
      const image = document.createElement('img'); image.src = prefix + item.imageUrl; image.alt = ''; image.width = 84; image.height = 84; row.append(image);
      const body = document.createElement('div'); row.append(body);
      const link = document.createElement('a'); link.href = prefix + 'pieces/' + id + '.html'; link.textContent = item.title; body.append(link);
      addText(body, 'small', '', 'Request current price');
      const controls = document.createElement('div'); controls.className = 'nest-cart-qty'; body.append(controls);
      const minus = addText(controls,'button','','−'); minus.type='button'; minus.setAttribute('aria-label','Decrease quantity of '+item.title); minus.dataset.qtyId=id; minus.dataset.qtyStep='-1';
      addText(controls,'span','',String(qty));
      const plus = addText(controls,'button','','+'); plus.type='button'; plus.setAttribute('aria-label','Increase quantity of '+item.title); plus.dataset.qtyId=id; plus.dataset.qtyStep='1';
      const remove = addText(body,'button','nest-cart-remove','Remove'); remove.type='button'; remove.dataset.remove=id;
      container.append(row);
    });
  };
  const renderState = () => {
    const cartCount = Object.values(cart).reduce((n, qty) => n + qty, 0);
    document.querySelectorAll('[data-cart-count]').forEach(node => node.textContent = String(cartCount));
    document.querySelectorAll('.nest-cart-trigger').forEach(node => node.setAttribute('aria-label', `Cart, ${cartCount} ${cartCount === 1 ? 'item' : 'items'}`));
    document.querySelectorAll('[data-fav-count]').forEach(node => node.textContent = String(favorites.size));
    document.querySelectorAll('[data-favorite]').forEach(button => {
      const on = favorites.has(button.dataset.favorite);
      button.setAttribute('aria-pressed', String(on));
      button.classList.toggle('tft-shop-card__wishlist--active', on);
      button.classList.toggle('nest-favorite-active', on);
      button.setAttribute('aria-label', (on ? 'Remove from' : 'Save to') + ' favorites');
    });
    buildCartRows(document.querySelector('#nest-cart-items'));
    buildCartRows(document.querySelector('#nest-cart-page-items'));
    const quote = document.querySelector('#nest-cart-quote');
    if (quote) {
      const summary = Object.entries(cart).map(([id,qty]) => `${qty} × ${byId.get(id).title}`).join('; ');
      quote.href = `contact.html${summary ? '?items=' + encodeURIComponent(summary) : ''}#enquire`;
      quote.textContent = summary ? 'Request a quote →' : 'Explore the collection →';
      if (!summary) quote.href='shop.html';
    }
    const favGrid = document.querySelector('#nest-favorites-grid');
    if (favGrid) {
      let count = 0;
      favGrid.querySelectorAll('.tft-shop-card').forEach(card => { card.hidden = !favorites.has(card.dataset.id); if (!card.hidden) count++; });
      document.querySelector('#nest-favorites-empty').hidden = count !== 0;
    }
  };
  document.addEventListener('click', event => {
    const favorite = event.target.closest('[data-favorite]');
    if (favorite) { const id=favorite.dataset.favorite; if (favorites.has(id)) favorites.delete(id); else favorites.add(id); save(); renderState(); return; }
    const add = event.target.closest('[data-add]');
    if (add) { const id=add.dataset.add; cart[id]=(cart[id]||0)+1; save(); renderState(); setCartOpen(true); return; }
    const qty = event.target.closest('[data-qty-id]');
    if (qty) { const id=qty.dataset.qtyId; cart[id]=Math.max(0,(cart[id]||0)+Number(qty.dataset.qtyStep)); if (!cart[id]) delete cart[id]; save(); renderState(); return; }
    const remove = event.target.closest('[data-remove]');
    if (remove) { delete cart[remove.dataset.remove]; save(); renderState(); return; }
    if (event.target.closest('.nest-cart-trigger')) { setCartOpen(true); return; }
    if (event.target.closest('.nest-cart-close') || event.target === cartDrawer) { setCartOpen(false); return; }
    if (event.target.closest('#nest-cart-clear')) { cart={}; save(); renderState(); return; }
  });
  document.addEventListener('keydown', event => { if (event.key === 'Escape') { setCartOpen(false); closeMenus(); closeShopFilters(); closeMobileMenu(); } });
  renderState();

  // Template mega menus retain their hover behavior and gain click/keyboard control.
  const menus = [...document.querySelectorAll('.tft-mega--has-dropdown')];
  function closeMenus() { menus.forEach(menu => { menu.dataset.open='false'; menu.querySelector('.tft-mega__trigger')?.setAttribute('aria-expanded','false'); }); }
  menus.forEach(menu => menu.querySelector('.tft-mega__trigger')?.addEventListener('click', () => {
    const open = menu.dataset.open !== 'true'; closeMenus(); menu.dataset.open=String(open); menu.querySelector('.tft-mega__trigger').setAttribute('aria-expanded',String(open));
  }));
  document.addEventListener('click', event => { if (!event.target.closest('.tft-mega--has-dropdown')) closeMenus(); });
  const mobileButton=document.querySelector('#nest-menu-toggle');
  const mobileNav=document.querySelector('#nest-mobile-nav');
  const setMobileMenuOpen=open=>{mobileNav.hidden=!open;mobileButton.setAttribute('aria-expanded',String(open));mobileButton.setAttribute('aria-label',open?'Close menu':'Open menu');};
  closeMobileMenu=()=>{if(!mobileNav?.hidden){setMobileMenuOpen(false);mobileButton.focus();}};
  mobileButton?.addEventListener('click', () => { setMobileMenuOpen(mobileNav.hidden); });
  mobileNav?.addEventListener('click',event=>{ if(event.target.closest('a')) setMobileMenuOpen(false); });

  // Split hero slider uses three real Nest gallery pieces.
  const hero = document.querySelector('#nest-hero-image');
  if (hero && window.NEST_HERO?.length) {
    let index=0; const slides=window.NEST_HERO;
    const show=() => {
      const slide=slides[index];
      hero.style.backgroundImage=`url('${slide.imageUrl}')`;
      const title=document.querySelector('#nest-hero-title'), accent=document.createElement('span');
      accent.className='tft-hero-split__title-script';accent.textContent=slide.accent;
      title.replaceChildren(document.createTextNode(slide.lead),document.createElement('br'),accent);
      document.querySelector('#nest-hero-desc').textContent=slide.description;
      document.querySelector('#nest-hero-card').textContent=slide.title;
      document.querySelector('#nest-hero-link').href='pieces/'+slide.id+'.html';
      document.querySelector('#nest-hero-thumb').src=slide.imageUrl;
      document.querySelectorAll('.tft-hero-split__vertical-dot').forEach((dot,i)=>dot.classList.toggle('tft-hero-split__vertical-dot--active',i===index));
    };
    document.querySelectorAll('[data-hero-step]').forEach(button=>button.addEventListener('click',()=>{index=(index+Number(button.dataset.heroStep)+slides.length)%slides.length;show();}));
    document.querySelectorAll('.tft-hero-split__vertical-dot').forEach((dot,i)=>{ dot.setAttribute('role','button'); dot.setAttribute('tabindex','0'); dot.setAttribute('aria-label','Show featured piece '+(i+1)); dot.addEventListener('click',()=>{index=i;show();}); dot.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();index=i;show();}}); });
  }
  document.querySelector('#nest-arrivals-next')?.addEventListener('click',()=>document.querySelector('#nest-arrivals-grid')?.scrollBy({left:300,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'}));

  // Search, category filters, sorting and the template's layout toggle.
  const grid=document.querySelector('#tft-shop-grid-container');
  if(grid){
    const cards=[...grid.querySelectorAll('.tft-shop-card')], search=document.querySelector('#tft-shop-search'), sort=document.querySelector('#tft-shop-sort');
    const checks=[...document.querySelectorAll('input[name="category"]')];
    const render=() => {
      const term=search.value.trim().toLowerCase(), selected=checks.filter(x=>x.checked).map(x=>x.value);
      const hits=cards.filter(card=>(!term||card.dataset.search.includes(term))&&(!selected.length||selected.includes(card.dataset.category)));
      if(sort.value==='name-asc') hits.sort((a,b)=>a.dataset.title.localeCompare(b.dataset.title));
      if(sort.value==='name-desc') hits.sort((a,b)=>b.dataset.title.localeCompare(a.dataset.title));
      if(sort.value==='category') hits.sort((a,b)=>a.dataset.category.localeCompare(b.dataset.category)||a.dataset.title.localeCompare(b.dataset.title));
      cards.forEach(card=>{card.hidden=true;});
      hits.forEach(card=>{card.hidden=false;grid.append(card);});
      document.querySelector('#tft-shop-item-count').textContent=`Showing ${hits.length} ${hits.length===1?'piece':'pieces'}`;
      document.querySelector('#nest-empty-results').hidden=hits.length>0;
    };
    const writeUrl=() => {const params=new URLSearchParams();if(search.value.trim())params.set('q',search.value.trim());checks.filter(x=>x.checked).forEach(x=>params.append('category',x.value));if(sort.value!=='featured')params.set('sort',sort.value);history.replaceState({},'',location.pathname+(params.size?'?'+params:''));};
    const readUrl=()=>{const params=new URLSearchParams(location.search);search.value=params.get('q')||'';checks.forEach(x=>x.checked=params.getAll('category').includes(x.value));sort.value=['featured','name-asc','name-desc','category'].includes(params.get('sort'))?params.get('sort'):'featured';render();};
    search.addEventListener('input',()=>{writeUrl();render();});sort.addEventListener('change',()=>{writeUrl();render();});checks.forEach(x=>x.addEventListener('change',()=>{writeUrl();render();}));
    const clear=()=>{search.value='';sort.value='featured';checks.forEach(x=>x.checked=false);writeUrl();render();search.focus();};
    document.querySelector('#tft-shop-clear-filters')?.addEventListener('click',clear);document.querySelector('#nest-empty-clear')?.addEventListener('click',clear);
    const panel=document.querySelector('#tft-shop-filters');
    const openFilters=document.querySelector('#tft-shop-open-filters');
    const closeFilters=document.querySelector('#tft-shop-close-filters');
    const backdrop=document.querySelector('#nest-filter-backdrop');
    const openShopFilters=()=>{
      panel.classList.add('nest-filters-open');
      panel.setAttribute('role','dialog');
      panel.setAttribute('aria-modal','true');
      panel.setAttribute('aria-hidden','false');
      backdrop.hidden=false;
      document.body.classList.add('nest-filters-visible');
      closeFilters.focus();
    };
    closeShopFilters=()=>{
      if(!panel.classList.contains('nest-filters-open')) return;
      panel.classList.remove('nest-filters-open');
      panel.removeAttribute('role');
      panel.removeAttribute('aria-modal');
      panel.setAttribute('aria-hidden','true');
      backdrop.hidden=true;
      document.body.classList.remove('nest-filters-visible');
      openFilters.focus();
    };
    openFilters?.addEventListener('click',openShopFilters);
    closeFilters?.addEventListener('click',closeShopFilters);
    backdrop?.addEventListener('click',closeShopFilters);
    panel.addEventListener('keydown',event=>{
      if(event.key!=='Tab') return;
      const focusable=[...panel.querySelectorAll('a[href],button:not([disabled]),input:not([disabled]),select:not([disabled])')].filter(node=>node.getClientRects().length);
      if(!focusable.length) { event.preventDefault(); return; }
      const first=focusable[0],last=focusable[focusable.length-1];
      if(event.shiftKey&&document.activeElement===first) { event.preventDefault(); last.focus(); }
      else if(!event.shiftKey&&document.activeElement===last) { event.preventDefault(); first.focus(); }
    });
    document.querySelector('#tft-btn-grid4')?.addEventListener('click',()=>{grid.className='tft-shop-grid tft-shop-grid--4col';document.querySelector('#tft-btn-grid4').classList.add('tft-shop-controls__mode-btn--active');document.querySelector('#tft-btn-grid2').classList.remove('tft-shop-controls__mode-btn--active');});
    document.querySelector('#tft-btn-grid2')?.addEventListener('click',()=>{grid.className='tft-shop-grid tft-shop-grid--2col';document.querySelector('#tft-btn-grid2').classList.add('tft-shop-controls__mode-btn--active');document.querySelector('#tft-btn-grid4').classList.remove('tft-shop-controls__mode-btn--active');});
    window.addEventListener('popstate',readUrl);readUrl();
  }

  const form=document.querySelector('#nest-enquiry-form');
  if(form){
    const params=new URLSearchParams(location.search), piece=params.get('piece'), cartItems=params.get('items'), service=params.get('service');
    if(cartItems) form.elements.message.value=`Please quote these pieces: ${cartItems}. Please confirm availability and item details.`;
    else if(piece) form.elements.message.value=`I am interested in ${piece}. Please share the current price, availability and item details.`;
    else if(service==='custom') form.elements.message.value='I would like to enquire about custom furniture. Please advise what details you need and how to request a quote.';
    else if(service==='upgrading') form.elements.message.value='I would like to enquire about furniture upgrading. Please advise what photos and details you need to assess the work.';
    form.addEventListener('submit',event=>{
      event.preventDefault();const error=document.querySelector('#nest-form-error');
      if(!form.checkValidity()){error.hidden=false;form.reportValidity();return;}
      error.hidden=true;const fields=new FormData(form);
      const subject='Nest Furniture enquiry';
      const body=`Name: ${fields.get('name')}\nEmail: ${fields.get('email')}\nPhone: ${fields.get('phone')||'Not provided'}\n\n${fields.get('message')}\n\nPage: ${location.href}`;
      location.href=`mailto:info@nestfurnituregh.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    });
  }
})();
