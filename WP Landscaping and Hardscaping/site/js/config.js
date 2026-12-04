/* =====================================================================
   WP Landscaping & Hardscaping: settings the owner should confirm.
   Everything a customer sees that is a business fact lives here or in
   build/site.json. Values marked PLACEHOLDER must be replaced before launch.
   ===================================================================== */
window.WP_CONFIG = {
  /* Where quote requests go.
     Leave formEndpoint empty and the form opens the customer's email app
     with the request filled in, addressed to `email` below.
     For real inbox delivery with photo uploads, create a free form at
     formspree.io (or Netlify Forms / Basin) and paste its URL here,
     e.g. "https://formspree.io/f/abcdwxyz". */
  formEndpoint: "",
  email: "hello@wplandscapingal.com",          // PLACEHOLDER
  phoneDisplay: "(334) 555-0142",              // PLACEHOLDER (555 = not a real number)
  phoneHref: "+13345550142",                   // PLACEHOLDER

  /* Planner price ranges. PLACEHOLDERS for the owner to set from his own
     pricing. They are shown to customers as planning ranges, never a quote.
     low/high are dollars per unit. */
  planner: [
    { id: "pavers",   name: "Paver or stone patio",        unit: "sq ft",        low: 16,   high: 30,   def: 300 },
    { id: "wall",     name: "Retaining wall",              unit: "sq ft of wall face", low: 35, high: 65, def: 120 },
    { id: "kitchen",  name: "Outdoor kitchen or fire pit", unit: "project",      low: 6000, high: 30000, def: 1, fixed: true },
    { id: "drain",    name: "French drain or drainage fix", unit: "linear ft",   low: 30,   high: 60,   def: 80 },
    { id: "sod",      name: "New sod",                     unit: "sq ft",        low: 1.25, high: 2.5,  def: 2000 },
    { id: "beds",     name: "Planting beds and shrubs",    unit: "sq ft of bed", low: 8,    high: 18,   def: 250 },
    { id: "straw",    name: "Pine straw or mulch refresh", unit: "sq ft of bed", low: 0.3,  high: 0.7,  def: 1500 },
    { id: "irrigation", name: "Irrigation system",         unit: "sq ft of lawn", low: 0.9, high: 1.6,  def: 4000 },
    { id: "lighting", name: "Landscape lighting",          unit: "fixtures",     low: 250,  high: 450,  def: 12 },
    { id: "tree",     name: "Tree removal",                unit: "trees",        low: 400,  high: 1800, def: 1 }
  ]
};
