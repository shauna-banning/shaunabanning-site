// Home Value Leads: receives shaunabanning.com/home-value form posts.
// Step 1 adds a row + emails Shauna. Step 2 fills in the same row (matched by Lead ID) + emails the details.
var SHEET_ID = "1au70ahGLiZcY_2m8BLOKmK_tYpeaNSKVujQXmT_gHXA";
var NOTIFY = "shaunasellstampa@gmail.com";
var HEADERS = ["Lead ID","Submitted","Name","Email","Address","Source","Phone","Timeline","Beds","Baths","Pool","Upgrades","Unique Features","Delivery Notes","Details Added","Status"];

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return ok_(); // honeypot: bots fill hidden field
  if (p.step === "dream") return dream_(p);
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var sh = sheet_();
    var tz = "America/New_York", now = Utilities.formatDate(new Date(), tz, "yyyy-MM-dd h:mm a");
    if (p.step === "2") {
      var row = findRow_(sh, p.id);
      var vals = [p.phone||"", p.timeline||"", p.beds||"", p.baths||"", p.pool||"", p.upgrades||"", p.features||"", p.delivery_notes||"", now];
      if (row) sh.getRange(row, 7, 1, vals.length).setValues([vals]);
      else sh.appendRow([p.id||"", now, p.name||"", p.email||"", p.address||"", "(details only)"].concat(vals).concat(["New"]));
      MailApp.sendEmail({ to: NOTIFY, subject: "🔥 Home value details: " + (p.address || p.email || p.id),
        body: "Phone: " + (p.phone||"") + "\nTimeline: " + (p.timeline||"") + "\nBeds/Baths: " + (p.beds||"?") + " / " + (p.baths||"?") +
              "\nPool: " + (p.pool||"") + "\nUpgrades: " + (p.upgrades||"") + "\nUnique: " + (p.features||"") + "\nDelivery notes: " + (p.delivery_notes||"") +
              "\n\nName: " + (p.name||"") + "\nEmail: " + (p.email||"") + "\nAddress: " + (p.address||"") + "\n\nCall them now. Sheet: https://docs.google.com/spreadsheets/d/" + SHEET_ID });
    } else {
      sh.appendRow([p.id||"", now, p.name||"", p.email||"", p.address||"", p.source||"", "", "", "", "", "", "", "", "", "", "New"]);
      MailApp.sendEmail({ to: NOTIFY, subject: "🏠 New home value lead: " + (p.address || p.email),
        body: "Name: " + (p.name||"(not given)") + "\nEmail: " + (p.email||"") + "\nAddress: " + (p.address||"") + "\nSource: " + (p.source||"") +
              "\n\nThey may still add phone + details on the thank-you page.\nSheet: https://docs.google.com/spreadsheets/d/" + SHEET_ID });
    }
  } finally { lock.releaseLock(); }
  return ok_();
}

function doGet() { return ok_(); }
function ok_() { return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON); }
function sheet_() {
  var sh = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
  if (sh.getLastRow() === 0) { sh.appendRow(HEADERS); sh.setFrozenRows(1); sh.getRange(1,1,1,HEADERS.length).setFontWeight("bold"); }
  return sh;
}
function findRow_(sh, id) {
  if (!id) return 0;
  var ids = sh.getRange(1, 1, sh.getLastRow(), 1).getValues();
  for (var i = ids.length - 1; i > 0; i--) if (String(ids[i][0]) === String(id)) return i + 1;
  return 0;
}
// Run once from the editor to grant permissions (Sheets + email).
function authorize() { sheet_(); MailApp.getRemainingDailyQuota(); }

// "Your Number" page (shaunabanning.com/your-number/): dream price -> "Dream Price" tab, one row per visit (matched by ID).
var DREAM_HEADERS = ["ID","Submitted","First Name","Email","Address","Dream Price","Source","Status"];
function dream_(p) {
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.openById(SHEET_ID), sh = ss.getSheetByName("Dream Price");
    if (!sh) { sh = ss.insertSheet("Dream Price", ss.getSheets().length); sh.appendRow(DREAM_HEADERS); sh.setFrozenRows(1); sh.getRange(1,1,1,DREAM_HEADERS.length).setFontWeight("bold"); }
    var now = Utilities.formatDate(new Date(), "America/New_York", "yyyy-MM-dd h:mm a");
    var price = Number(String(p.price||"").replace(/\D/g,"")) || "";
    var status = p.partial ? "Number only" : "New";
    var vals = [p.id||"", now, p.name||"", p.email||"", p.address||"", price, p.source||"", status];
    var row = findRow_(sh, p.id);
    if (row) sh.getRange(row, 1, 1, vals.length).setValues([vals]); else sh.appendRow(vals);
    if (!row) { try { dreamPing_(p, price); } catch (err) { console.error("ping failed: " + err); } } // one phone ping per visitor
    sh.getRange(2, 6, Math.max(sh.getLastRow()-1,1), 1).setNumberFormat("$#,##0");
    var money = price ? "$" + price.toLocaleString("en-US") : "(no number)";
    MailApp.sendEmail({ to: NOTIFY,
      subject: (p.partial ? "🖤 Number only: " : "🖤 Dream price: ") + money + " | " + (p.address || p.email || p.name || "unknown"),
      body: "Their number: " + money + "\nName: " + (p.name||"") + "\nEmail: " + (p.email||(p.partial?"(not yet; they may finish)":"")) +
            "\nAddress: " + (p.address||"") + "\nSource: " + (p.source||"") +
            "\n\nPull comps, then call or text within the hour. Tell them plainly what it would take.\nSheet: https://docs.google.com/spreadsheets/d/" + SHEET_ID });
  } finally { lock.releaseLock(); }
  return ok_();
}

// Speed to signal: a 10-minute event starting in 1 minute with a pop-up at start, on Shauna's own calendar (no guests).
function dreamPing_(p, price) {
  var k = price ? "$" + (price >= 1000000 ? (Math.round(price / 10000) / 100) + "M" : Math.round(price / 1000) + "K") : "number";
  var who = p.name || p.email || "new lead";
  var start = new Date(Date.now() + 60 * 1000), end = new Date(start.getTime() + 10 * 60 * 1000);
  var first = (p.name || "").split(" ")[0];
  var ev = CalendarApp.getDefaultCalendar().createEvent("📞 Call " + who + " · " + k + (p.address ? " · " + p.address : ""), start, end, {
    description: "YOUR NUMBER lead" + (p.partial ? " (number only so far; they may still add email)" : "") +
      "\n\nNumber: " + (price ? "$" + price.toLocaleString("en-US") : "?") + "\nName: " + (p.name || "") + "\nEmail: " + (p.email || "") +
      "\nAddress: " + (p.address || "") + "\nSource: " + (p.source || "") +
      "\n\nOpener text:\nHi" + (first ? " " + first : "") + ", it's Shauna. Thank you for trusting me with your number. I'm pulling what's sold near you now so I can tell you plainly what it would take. Is a quick call today or tomorrow easier?" +
      "\n\nSheet: https://docs.google.com/spreadsheets/d/" + SHEET_ID });
  ev.removeAllReminders(); ev.addPopupReminder(0);
}
// Run ONCE from the editor after the calendar ping was added: grants Calendar permission + makes a test event.
function authorizeCalendar() {
  var ev = CalendarApp.getDefaultCalendar().createEvent("✅ Your Number phone ping works (delete me)", new Date(Date.now() + 2 * 60 * 1000), new Date(Date.now() + 12 * 60 * 1000));
  ev.removeAllReminders(); ev.addPopupReminder(0);
}
