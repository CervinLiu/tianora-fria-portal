/*
 * APP API — VIRTUAL / FICTIONAL
 * Uses only the trusted origin in APP_CONFIG; callers cannot redirect bearer
 * tokens to an attacker-controlled host through URL parameters or localStorage.
 */
(function () {
  'use strict';

  var USER_TOKEN_KEY = 'tianora.auth_token';
  var ADMIN_TOKEN_KEY = 'tianora.admin_token';

  // Remove credentials created by the old offline-demo implementation.
  try {
    ['tianora.users', 'tianora.session', 'tianora.records', 'tianora.admin_session',
      USER_TOKEN_KEY, ADMIN_TOKEN_KEY].forEach(function (key) {
      window.localStorage.removeItem(key);
    });
  } catch (e) { /* storage may be unavailable */ }

  function read(key) {
    try {
      return window.sessionStorage.getItem(key) || '';
    } catch (e) {
      return '';
    }
  }

  function write(key, value) {
    try {
      if (value) {
        window.sessionStorage.setItem(key, value);
      } else {
        window.sessionStorage.removeItem(key);
      }
    } catch (e) { /* private browsing may disable storage */ }
    return value || '';
  }

  function base() {
    var cfg = window.APP_CONFIG;
    if (!cfg || typeof cfg.getApiBase !== 'function') return '';
    return cfg.getApiBase();
  }

  function timeoutMs() {
    var cfg = window.APP_CONFIG;
    return (cfg && cfg.timeoutMs) || 8000;
  }

  function tokenOf(auth) {
    if (auth === 'admin') return read(ADMIN_TOKEN_KEY);
    if (auth) return read(USER_TOKEN_KEY);
    return '';
  }

  function request(method, path, body, auth) {
    var root = base();
    if (!root) {
      return Promise.reject(withStatus(new Error('no-api-base'), 0, null));
    }

    var ctrl = (typeof AbortController === 'function') ? new AbortController() : null;
    var init = {
      method: method,
      headers: { 'Content-Type': 'application/json' }
    };
    var token = tokenOf(auth);
    if (token) init.headers['Authorization'] = 'Bearer ' + token;
    if (body !== undefined) init.body = JSON.stringify(body);
    if (ctrl) init.signal = ctrl.signal;

    var timed = new Promise(function (resolve, reject) {
      window.setTimeout(function () {
        if (ctrl) { try { ctrl.abort(); } catch (e) {} }
        reject(withStatus(new Error('timeout'), 0, null));
      }, timeoutMs());
    });

    var sent = window.fetch(root + path, init).catch(function (e) {
      throw withStatus(e instanceof Error ? e : new Error('network'), 0, null);
    });

    return Promise.race([sent, timed]).then(function (res) {
      return res.text().then(function (text) {
        var payload = null;
        try { payload = text ? JSON.parse(text) : null; } catch (e) { payload = null; }
        if (!res.ok) {
          throw withStatus(new Error('http-' + res.status), res.status, payload);
        }
        return payload;
      });
    });
  }

  function withStatus(err, status, payload) {
    err.status = status;
    err.payload = payload;
    return err;
  }

  function messageOf(err) {
    var p = err && err.payload;
    if (!p) return '';
    var e = p.error || (p.detail && p.detail.error) || null;
    if (e && e.message) return String(e.message);
    if (p.message) return String(p.message);
    return '';
  }

  window.APP_API = {
    USER_TOKEN_KEY: USER_TOKEN_KEY,
    ADMIN_TOKEN_KEY: ADMIN_TOKEN_KEY,
    request: request,
    get: function (path, auth) { return request('GET', path, undefined, auth); },
    post: function (path, body, auth) { return request('POST', path, body, auth); },
    patch: function (path, body, auth) { return request('PATCH', path, body, auth); },
    del: function (path, auth) { return request('DELETE', path, undefined, auth); },
    userToken: function () { return read(USER_TOKEN_KEY); },
    setUserToken: function (t) { return write(USER_TOKEN_KEY, t); },
    adminToken: function () { return read(ADMIN_TOKEN_KEY); },
    setAdminToken: function (t) { return write(ADMIN_TOKEN_KEY, t); },
    isOffline: function (err) { return !err || err.status === 0; },
    message: messageOf
  };
})();
