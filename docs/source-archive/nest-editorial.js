/* Accessible navigation, catalogue discovery and enquiry actions for Nest Furniture. */
(() => {
  'use strict';

  const menuButton = document.querySelector('.menu-toggle');
  const mobileNav = document.querySelector('#mobile-nav');
  const setMenu = (open) => {
    if (!menuButton || !mobileNav) return;
    mobileNav.hidden = !open;
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  };
  menuButton?.addEventListener('click', () => setMenu(mobileNav.hidden));
  mobileNav?.addEventListener('click', (event) => {
    if (event.target.closest('a')) setMenu(false);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') setMenu(false);
  });
  window.addEventListener('resize', () => {
    if (window.innerWidth > 860) setMenu(false);
  });

  const grid = document.querySelector('#piece-grid');
  if (grid) {
    const cards = [...grid.querySelectorAll('.piece-card')];
    const queryInput = document.querySelector('#catalogue-query');
    const checks = [...document.querySelectorAll('.filter-panel input[name="category"]')];
    const sortInput = document.querySelector('#sort-pieces');
    const count = document.querySelector('#result-count');
    const empty = document.querySelector('#empty-state');
    const pager = document.querySelector('#pagination');
    const chips = document.querySelector('#active-filters');
    const panel = document.querySelector('#filter-panel');
    const openButton = document.querySelector('.filter-open');
    const closeButton = document.querySelector('.filter-close');
    const pageSize = 9;
    let page = 1;

    const readUrl = () => {
      const params = new URLSearchParams(location.search);
      queryInput.value = params.get('q') || '';
      const selected = params.getAll('category');
      checks.forEach((check) => { check.checked = selected.includes(check.value); });
      sortInput.value = ['featured', 'name-asc', 'name-desc', 'category'].includes(params.get('sort')) ? params.get('sort') : 'featured';
      page = Math.max(1, Number.parseInt(params.get('page') || '1', 10) || 1);
      render();
    };

    const writeUrl = (replace = false) => {
      const params = new URLSearchParams();
      if (queryInput.value.trim()) params.set('q', queryInput.value.trim());
      checks.filter((check) => check.checked).forEach((check) => params.append('category', check.value));
      if (sortInput.value !== 'featured') params.set('sort', sortInput.value);
      if (page > 1) params.set('page', String(page));
      const next = `${location.pathname}${params.size ? '?' + params.toString() : ''}${location.hash}`;
      history[replace ? 'replaceState' : 'pushState']({}, '', next);
    };

    const render = () => {
      const term = queryInput.value.trim().toLocaleLowerCase();
      const selected = checks.filter((check) => check.checked).map((check) => check.value);
      const matches = cards.filter((card) => (!term || card.dataset.search.includes(term)) && (!selected.length || selected.includes(card.dataset.category)));
      const sorted = [...matches];
      if (sortInput.value === 'name-asc') sorted.sort((a, b) => a.dataset.title.localeCompare(b.dataset.title));
      if (sortInput.value === 'name-desc') sorted.sort((a, b) => b.dataset.title.localeCompare(a.dataset.title));
      if (sortInput.value === 'category') sorted.sort((a, b) => a.dataset.category.localeCompare(b.dataset.category) || a.dataset.title.localeCompare(b.dataset.title));
      const pageCount = Math.max(1, Math.ceil(sorted.length / pageSize));
      page = Math.min(page, pageCount);
      cards.forEach((card) => { card.hidden = true; });
      sorted.forEach((card, index) => {
        if (index >= (page - 1) * pageSize && index < page * pageSize) {
          card.hidden = false;
          grid.append(card);
        }
      });
      count.textContent = sorted.length
        ? `Showing ${(page - 1) * pageSize + 1}–${Math.min(page * pageSize, sorted.length)} of ${sorted.length} ${sorted.length === 1 ? 'piece' : 'pieces'}`
        : 'Showing 0 pieces';
      empty.hidden = sorted.length !== 0;
      pager.replaceChildren();
      if (pageCount > 1 && sorted.length) {
        for (let number = 1; number <= pageCount; number += 1) {
          const button = document.createElement('button');
          button.type = 'button';
          button.textContent = String(number);
          button.setAttribute('aria-label', `Go to catalogue page ${number}`);
          if (number === page) button.setAttribute('aria-current', 'page');
          button.addEventListener('click', () => {
            page = number;
            writeUrl();
            render();
            document.querySelector('#catalogue').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
          });
          pager.append(button);
        }
      }
      chips.replaceChildren();
      selected.forEach((category) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.textContent = `${category} ×`;
        button.setAttribute('aria-label', `Remove ${category} filter`);
        button.addEventListener('click', () => {
          const check = checks.find((candidate) => candidate.value === category);
          if (check) check.checked = false;
          page = 1;
          writeUrl();
          render();
        });
        chips.append(button);
      });
    };

    document.querySelector('.catalogue-search')?.addEventListener('submit', (event) => {
      event.preventDefault();
      page = 1;
      writeUrl();
      render();
    });
    checks.forEach((check) => check.addEventListener('change', () => { page = 1; writeUrl(); render(); }));
    sortInput.addEventListener('change', () => { page = 1; writeUrl(); render(); });
    document.querySelectorAll('.clear-filters').forEach((button) => button.addEventListener('click', () => {
      checks.forEach((check) => { check.checked = false; });
      queryInput.value = '';
      sortInput.value = 'featured';
      page = 1;
      writeUrl();
      render();
      queryInput.focus();
    }));
    const setPanel = (open) => {
      panel.classList.toggle('is-open', open);
      openButton?.setAttribute('aria-expanded', String(open));
      if (open) closeButton?.focus(); else openButton?.focus();
    };
    openButton?.addEventListener('click', () => setPanel(true));
    closeButton?.addEventListener('click', () => setPanel(false));
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && panel.classList.contains('is-open')) setPanel(false);
    });
    window.addEventListener('popstate', readUrl);
    readUrl();
  }

  const form = document.querySelector('#enquiry-form');
  if (form) {
    const params = new URLSearchParams(location.search);
    const piece = params.get('piece');
    if (piece) {
      form.elements.type.value = 'Furniture enquiry';
      form.elements.message.value = `I am interested in ${piece}. Please share the current price, availability and details.`;
    }
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const error = form.querySelector('.form-error');
      if (!form.checkValidity()) {
        error.textContent = 'Please complete the required fields with a valid email address.';
        error.hidden = false;
        form.reportValidity();
        return;
      }
      error.hidden = true;
      const fields = new FormData(form);
      const subject = `Nest Furniture enquiry — ${fields.get('type')}`;
      const body = `Name: ${fields.get('name')}\nEmail: ${fields.get('email')}\nPhone: ${fields.get('phone') || 'Not provided'}\nEnquiry: ${fields.get('type')}\n\n${fields.get('message')}\n\nPage: ${location.href}`;
      location.href = `mailto:info@nestfurnituregh.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    });
  }

  const zoom = document.querySelector('.image-zoom');
  const dialog = document.querySelector('.image-dialog');
  zoom?.addEventListener('click', () => dialog?.showModal());
  dialog?.querySelector('.dialog-close')?.addEventListener('click', () => dialog.close());
  dialog?.addEventListener('click', (event) => { if (event.target === dialog) dialog.close(); });

  const share = document.querySelector('.share-button');
  share?.addEventListener('click', async () => {
    const url = location.href;
    const title = document.title;
    try {
      if (navigator.share) await navigator.share({title, url});
      else if (navigator.clipboard) {
        await navigator.clipboard.writeText(url);
        share.textContent = 'Link copied ✓';
        setTimeout(() => { share.textContent = 'Share this piece ↗'; }, 2500);
      } else location.href = `mailto:?subject=${encodeURIComponent(title)}&body=${encodeURIComponent(url)}`;
    } catch (error) {
      if (error.name !== 'AbortError') location.href = `mailto:?subject=${encodeURIComponent(title)}&body=${encodeURIComponent(url)}`;
    }
  });
})();
