window.BrightAuth = (() => {
  let mode = 'login';
  const close = () => document.querySelector('#auth-layer')?.remove();
  function open() {
    close();
    const user = BrightAPI.user;
    const layer = document.createElement('div');
    layer.id = 'auth-layer';
    layer.className = 'modal-backdrop';
    layer.innerHTML = user
      ? `<section class="auth-modal" role="dialog" aria-modal="true" aria-labelledby="auth-title"><button class="modal-close" data-close aria-label="Close">×</button><div class="eyebrow">YOUR LEARNING ACCOUNT</div><h2 id="auth-title">Hello, ${escapeText(user.name)}</h2><p>Your learning record is saved to this account.</p><button class="primary-btn auth-wide" data-logout>Sign out</button></section>`
      : `<section class="auth-modal" role="dialog" aria-modal="true" aria-labelledby="auth-title"><button class="modal-close" data-close aria-label="Close">×</button><div class="eyebrow">SAVE YOUR PROGRESS</div><h2 id="auth-title">${mode === 'login' ? 'Welcome back' : 'Create your account'}</h2><p>Use an account to keep your XP, lessons and vocabulary across sessions.</p><div class="auth-tabs"><button data-mode="login" class="${mode === 'login' ? 'active' : ''}">Sign in</button><button data-mode="register" class="${mode === 'register' ? 'active' : ''}">Create account</button></div><form id="auth-form">${mode === 'register' ? '<label>Your name<input name="name" autocomplete="name" minlength="2" maxlength="80" required></label>' : ''}<label>Email<input name="email" type="email" autocomplete="email" required></label><label>Password<input name="password" type="password" autocomplete="${mode === 'login' ? 'current-password' : 'new-password'}" minlength="8" required></label><p class="auth-error" id="auth-error" role="alert"></p><button class="primary-btn auth-wide">${mode === 'login' ? 'Sign in' : 'Create account'}</button></form><small class="auth-note">You can keep exploring in guest mode without an account.</small></section>`;
    document.body.append(layer);
    layer.addEventListener('click', e => {
      if (e.target === layer || e.target.closest('[data-close]')) close();
      const tab = e.target.closest('[data-mode]');
      if (tab) { mode = tab.dataset.mode; open(); }
      if (e.target.closest('[data-logout]')) { BrightAPI.clearSession(); xp=Number(localStorage.getItem('bright_xp')||0);coins=Number(localStorage.getItem('bright_coins')||0);savedWords=JSON.parse(localStorage.getItem('bright_words')||'null')||starterWords;close(); updateProfile(); render(); toast('You are signed out. Guest mode is ready.'); }
    });
    layer.querySelector('#auth-form')?.addEventListener('submit', async e => {
      e.preventDefault();
      const form = new FormData(e.currentTarget);
      const data = Object.fromEntries(form.entries());
      const error = layer.querySelector('#auth-error');
      const button = e.currentTarget.querySelector('button[type="submit"], .primary-btn');
      button.disabled = true; button.textContent = 'Please wait…';
      try {
        const session = await BrightAPI.request(`/auth/${mode === 'login' ? 'login' : 'register'}`, { method: 'POST', body: JSON.stringify(data) });
        BrightAPI.saveSession(session); close(); updateProfile(); await syncProgress(); render(); toast(`Welcome, ${session.user.name}!`);
      } catch (err) { error.textContent = err.message; button.disabled = false; button.textContent = mode === 'login' ? 'Sign in' : 'Create account'; }
    });
  }
  function escapeText(value) { const el = document.createElement('span'); el.textContent = value; return el.innerHTML; }
  return { open };
})();
