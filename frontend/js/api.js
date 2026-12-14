// One small API client shared by the dashboard modules. The app remains usable
// as a local demo when the FastAPI server is not running.
window.BrightAPI = (() => {
  const base = 'http://127.0.0.1:8000/api/v1';
  const tokenKey = 'bright_token';
  async function request(path, options = {}) {
    const token = localStorage.getItem(tokenKey);
    const headers = { ...(options.body ? { 'Content-Type': 'application/json' } : {}), ...(token ? { Authorization: `Bearer ${token}` } : {}), ...(options.headers || {}) };
    const response = await fetch(`${base}${path}`, { ...options, headers });
    if (!response.ok) {
      let detail = `Request failed (${response.status})`;
      try { detail = (await response.json()).detail || detail; } catch {}
      throw new Error(detail);
    }
    return response.status === 204 ? null : response.json();
  }
  return {
    request,
    get token() { return localStorage.getItem(tokenKey); },
    saveSession(data) { localStorage.setItem(tokenKey, data.access_token); localStorage.setItem('bright_user', JSON.stringify(data.user)); },
    clearSession() { localStorage.removeItem(tokenKey); localStorage.removeItem('bright_user'); },
    get user() { try { return JSON.parse(localStorage.getItem('bright_user') || 'null'); } catch { return null; } }
  };
})();
