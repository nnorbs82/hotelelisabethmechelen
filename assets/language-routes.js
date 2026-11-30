/* One URL per language. Shared by the static build and the browser. */
(() => {
  'use strict';
  const languages = ['en','nl','fr','es','de'];
  const pages = ['index','rooms','facilities','packages','meetings','info','attractions','grouprequest','careers','policies','privacypolicy','termsandconditions'];
  const names = {en:'English',nl:'Nederlands',fr:'Français',es:'Español',de:'Deutsch'};
  const locales = {en:'en-GB',nl:'nl-NL',fr:'fr-FR',es:'es-ES',de:'de-DE'};
  const labels = {
    en:{privacy:'Privacy policy',terms:'Terms & conditions',policies:'Hotel policies',home:'Hotel Elisabeth home',navigation:'Main navigation',language:'Language selector',menu:'Open menu'},
    nl:{privacy:'Privacybeleid',terms:'Algemene voorwaarden',policies:'Hotelbeleid',home:'Hotel Elisabeth startpagina',navigation:'Hoofdnavigatie',language:'Taal kiezen',menu:'Menu openen'},
    fr:{privacy:'Politique de confidentialité',terms:'Conditions générales',policies:'Politiques de l’hôtel',home:'Accueil Hotel Elisabeth',navigation:'Navigation principale',language:'Choisir la langue',menu:'Ouvrir le menu'},
    es:{privacy:'Política de privacidad',terms:'Términos y condiciones',policies:'Políticas del hotel',home:'Inicio de Hotel Elisabeth',navigation:'Navegación principal',language:'Seleccionar idioma',menu:'Abrir menú'},
    de:{privacy:'Datenschutzerklärung',terms:'Allgemeine Geschäftsbedingungen',policies:'Hotelrichtlinien',home:'Hotel Elisabeth Startseite',navigation:'Hauptnavigation',language:'Sprache auswählen',menu:'Menü öffnen'}
  };
  function pageOf(path) {
    const name = path.split('/').pop() || 'index.html';
    const page = name.replace(/\.html$/,'').replace(/-(nl|fr|es|de)$/,'');
    return pages.includes(page) ? page : ({privacy:'privacypolicy',terms:'termsandconditions'}[page] || null);
  }
  function route(page, language) {
    if (!pages.includes(page) || !languages.includes(language)) throw new Error('Unknown language route');
    return page + (language === 'en' ? '' : '-' + language) + '.html';
  }
  function localizedUrl(raw, language, current) {
    const url = new URL(raw, current);
    if (url.origin !== new URL(current).origin) return null;
    const page = pageOf(url.pathname);
    if (!page) return null;
    url.pathname = url.pathname.replace(/[^/]*$/, route(page, language));
    url.searchParams.delete('lang');
    return url;
  }
  function legacyTarget(current) {
    const url = new URL(current), language = url.searchParams.get('lang');
    return languages.includes(language) ? localizedUrl(current, language, current)?.href : null;
  }
  const api = {languages,pages,names,locales,labels,pageOf,route,localizedUrl,legacyTarget};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;
  window.ElisabethLanguages = api;
  const language = document.documentElement.dataset.siteLanguage;
  if (!languages.includes(language)) return;
  const target = legacyTarget(location.href);
  if (target && target !== location.href && !window.__ELISABETH_PRERENDER__) location.replace(target);

  api.sync = () => {
    const copy = labels[language];
    document.querySelectorAll('a[href]').forEach(link => {
      const raw = link.getAttribute('href');
      if (!raw || raw.startsWith('#') || link.closest('.lang-menu')) return;
      const url = localizedUrl(raw, language, location.href);
      if (url) link.setAttribute('href', url.pathname.split('/').pop() + url.search + url.hash);
      else if (link.hostname === 'app.mews.com' && link.pathname.startsWith('/distributor/')) {
        const booking = new URL(link.href);
        booking.searchParams.set('language',locales[language]);
        link.href = booking.href;
      }
    });
    document.querySelectorAll('.lang-menu a[hreflang]').forEach(link => {
      const url = localizedUrl(location.href,link.hreflang,location.href);
      if (url) link.setAttribute('href',url.pathname.split('/').pop()+url.search+url.hash);
    });
    document.querySelectorAll('a[href]').forEach(link => {
      if (link.closest('.lang-menu') || new URL(link.href).origin !== location.origin) return;
      const page = pageOf(new URL(link.href).pathname);
      if (page === 'privacypolicy') link.textContent = copy.privacy;
      if (page === 'termsandconditions') link.textContent = copy.terms;
      if (page === 'policies') link.textContent = copy.policies;
    });
    document.querySelector('.brand')?.setAttribute('aria-label',copy.home);
    document.querySelector('.main-nav')?.setAttribute('aria-label',copy.navigation);
    document.querySelector('.lang-toggle')?.setAttribute('aria-label',copy.language);
    document.querySelector('.menu-toggle:not([aria-expanded="true"])')?.setAttribute('aria-label',copy.menu);
  };
  document.addEventListener('DOMContentLoaded',api.sync);
  window.addEventListener('pageshow',api.sync);
})();
