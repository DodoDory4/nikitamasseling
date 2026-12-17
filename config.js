/* ============================================================
   CONFIG — alles wat je zelf moet invullen staat in dit bestand.
   Pas een waarde aan, sla op, klaar. Je hoeft nergens anders te zijn.
   ============================================================ */
window.SITE = {
  /* --- 1. PLACEHOLDERS: vul deze in ------------------------- */
  email: "contact@nikitamasseling.com",                     // bijv. "hallo@nikitamasseling.com"
  kofiUrl: "KOFI_URL",                 // bijv. "https://ko-fi.com/nikitamasseling"
  instagramHandle: "nikitamasseling",    // zonder @, bijv. "nikitamasseling"

  /* --- 2. Vaste links --------------------------------------- */
  tiktokHandle: "nikitamasseling",
  moaiUrl: "https://moaithebrand.com?sca_ref=12484037.cF4WWWBnthUSU",

  /* --- 2b. Affiliate-codes (pagina "Spullen") ---------------
     Leeg laten = links werken gewoon, maar zonder commissie.     */
  affiliate: {
    amazonTag: "nikitamasseli-21",                   // bijv. "nikitamassel-21" (Amazon PartnerNet)
    bolSiteId: "1567756"                    // bijv. "1234567" (bol Affiliate Programma)
  },

  /* --- 3. Foto's: vervang de bestanden in /assets ----------- */
  images: {
    hero: "assets/hero.jpg",           // liggend, min. 2000px breed
    about: "assets/about.jpg",         // staand, jij + Bailey
    moai: "assets/moai.jpg"            // staand, jij op je sup
  },

  /* --- 4. Design: "editorial" | "kust" | "zonsondergang" | "zee" */
  design: "editorial",

  /* --- 5. Statistieken voor de mediakit --------------------- */
  stats: {
    date:      { nl: "17 dec 2026", en: "17 Dec 2026" },
    followers: { nl: "5.967",       en: "5,967" },
    likes:     { nl: "47,3K",       en: "47.3K" },
    igFollowers: { nl: "7,1K",      en: "7.1K" },
    topViews:  { nl: "281K",        en: "281K" }
  },

  /* --- 6. TikTok-video's ------------------------------------
     Video toevoegen: kopieer een regel en plak het nummer uit de
     TikTok-link (…/video/DIT_NUMMER) bij id.                    */
  videos: [
    { id: "7696551344705899809", views: { nl: "196K",  en: "196K"  },
      nl: "Een dagje met klusjes",            en: "A day of van chores" },
    { id: "7699129890343243040", views: { nl: "54K",   en: "54K"   },
      nl: "Kusthike naar een verborgen baai", en: "Coastal hike to a hidden bay" },
    { id: "7703204911265205536", views: { nl: "12,6K", en: "12.6K" },
      nl: "Walstroom testen",                 en: "Testing shore power" },
    { id: "7699842492828486944", views: { nl: "12K",   en: "12K"   },
      nl: "Regenachtige vanlife-dag",         en: "A rainy vanlife day" }
  ],

  /* --- 7. Instagram-posts -----------------------------------
     Plak hier 3 tot 6 links van je eigen posts of reels, bijv.
     "https://www.instagram.com/p/ABC123/",
     Laat je de lijst leeg, dan toont de site nette lege plekken. */
  instagramPosts: [
    "https://www.instagram.com/p/DgFGGbRCIUa/",
    "https://www.instagram.com/p/Del1eD_iAUe/",
    "https://www.instagram.com/p/DeRo-LviIFF/"
  ]
};
