/*
 * APP CONFIG — VIRTUAL / FICTIONAL
 * API origin is intentionally code-configured: never accept it from a URL
 * parameter or browser storage because authenticated requests carry a bearer
 * token. Set this value to the trusted backend origin before deployment.
 */
(function () {
  'use strict';

  window.APP_CONFIG = {
    // Local development default. Replace only with the reviewed HTTPS API origin.
    apiBase: 'http://127.0.0.1:7860',
    timeoutMs: 8000,
    getApiBase: function () {
      return String(this.apiBase || '').trim().replace(/\/+$/, '');
    }
  };
})();
