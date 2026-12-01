# Greetings (extra posts, key DATE-greet) and January 2027 daily posts.
# Run after adapt.py (needs cover, code, bullets, cta, cards, single, list_single).
HT={"c":"#medicalcoding #medicalbilling #rcm #revenuecyclemanagement #healthcarecareers","a":"#arcaller #accountsreceivable #denialmanagement #medicalbilling #rcm","p":"#practicemanagement #medicalbilling #revenuecycle #rcm #healthcarefinance","j":"#rcmcareers #healthcarecareers #medicalbilling #medicalcoding #remotejobs","cr":"#credentialing #providerenrollment #caqh #medicalbilling #rcm"}
CAPJ={}

# ---------- GREETINGS ----------
single("1204_greet","HAPPY HANUKKAH","Happy Hanukkah.","Wishing light, warmth and peace to everyone celebrating over the eight nights, and to all the healthcare teams marking it this year.",dark=True)
CAPJ["2026-12-04-greet"]=("1204_greet","Happy Hanukkah to everyone celebrating, from all of us at RCMAXIS. Wishing you eight nights of light and peace.\n\n#happyhanukkah #hanukkah #rcmaxis #healthcare #medicalbilling")
single("1224_greet","CHRISTMAS EVE","Home for the holidays.","To every front desk, coder, biller and AR caller closing out the year: thank you. Enjoy tonight with the people who matter.",dark=True)
CAPJ["2026-12-24-greet"]=("1224_greet","Christmas Eve wishes from RCMAXIS. Thank you to everyone who keeps US healthcare running, especially this week.\n\n#christmaseve #rcmaxis #healthcare #medicalbilling #rcm")
single("1226_greet","HAPPY KWANZAA","Happy Kwanzaa.","Wishing joy, community and reflection to everyone celebrating from December 26 to January 1.",dark=True)
CAPJ["2026-12-26-greet"]=("1226_greet","Happy Kwanzaa to everyone celebrating, from all of us at RCMAXIS.\n\n#happykwanzaa #kwanzaa #rcmaxis #healthcare")
single("0101_greet","HAPPY NEW YEAR","Hello, 2027.","Thank you for learning, building and growing with us. Here's to a year of clean claims, fewer denials and new careers in US RCM.",dark=True)
CAPJ["2027-01-01-greet"]=("0101_greet","Happy New Year from RCMAXIS. Thank you for being here. Let's make 2027 a year of clean claims and new careers.\n\n#happynewyear #2027 #rcmaxis #medicalbilling #rcm")
single("0114_greet","FESTIVAL GREETINGS","Happy Lohri, Uttarayan, Makar Sankranti and Pongal.","May the season bring a fresh harvest, bright skies full of kites and a strong start to the year for you and your family.",dark=True)
CAPJ["2027-01-14-greet"]=("0114_greet","Happy Lohri, Uttarayan, Makar Sankranti and Pongal from all of us at RCMAXIS. Wishing you and your family a joyful harvest season.\n\n#makarsankranti #uttarayan #pongal #lohri #rcmaxis")
single("0118_greet","MARTIN LUTHER KING JR. DAY","Honoring Dr. Martin Luther King Jr.","Today we remember his work for justice, equality and service to others. Many US offices and payers are closed today.",dark=True)
CAPJ["2027-01-18-greet"]=("0118_greet","Honoring the life and legacy of Dr. Martin Luther King Jr. today.\n\n#mlkday #martinlutherkingjr #rcmaxis #healthcare")
single("0126_greet","REPUBLIC DAY","Happy Republic Day.","Celebrating the Constitution of India and the people who build, serve and work with pride every day. Jai Hind.",dark=True)
CAPJ["2027-01-26-greet"]=("0126_greet","Happy Republic Day from all of us at RCMAXIS. Jai Hind.\n\n#republicday #india #jaihind #rcmaxis")

# ---------- JANUARY DAILY POSTS ----------
n=6
cover("0101_s1","NEW YEAR, NEW RULES","5 things that change in January","What every US practice resets",1,n)
code("0101_s2","Deductibles","Most patients start the year owing their full deductible again","Estimate and collect patient balances at the visit.",2,n)
code("0101_s3","Plans","Open enrollment changes take effect, including Medicare Advantage switches","Re-verify coverage at every visit this month.",3,n)
code("0101_s4","Codes","The new CPT code set takes effect on January 1","Update superbills and check deleted or revised codes.",4,n)
code("0101_s5","Fees","The new Medicare Physician Fee Schedule applies to services from January 1","Check payments against the new rates.",5,n)
cta("0101_s6","New year, clean start.","Save this for your January checklist.\nFollow @rcm.axis",6,n)
CAPJ["2027-01-01"]=("0101","January 1 resets more than the calendar. Five things that change for US practices, and what to do about each.\n\nSave this for your January checklist.\n\n"+HT["p"])

single("0102","JANUARY TIP","Deductibles just reset.","Early in the year, patients owe more out of pocket. Share a cost estimate before the visit and collect at check-in, not months later.")
CAPJ["2027-01-02"]=("0102","January means reset deductibles. Patients owe more early in the year, so estimates and time-of-service collection matter most now.\n\n"+HT["p"])

single("0103","NEW YEAR GOAL","Learn one new RCM skill in 2027.","Denials, coding, payment posting or credentialing. Pick one, go deep, and you'll be more valuable to every team you join.",dark=True)
CAPJ["2027-01-03"]=("0103","One skill, learned well, changes a career. Which RCM skill are you working on this year?\n\nTell us below.\n\n"+HT["j"])

n=5
cover("0104_s1","FRONT DESK","January eligibility checklist","New year, new coverage",1,n)
bullets("0104_s2","Re-verify everyone",["Run eligibility for every patient, even regulars","Coverage that was active in December may have ended"],2,n)
bullets("0104_s3","Ask the right question",["Has your insurance changed this year?","Scan the new card, front and back"],3,n)
bullets("0104_s4","Watch for plan switches",["Medicare Advantage changes take effect January 1","Employer plans often renew in January"],4,n)
cta("0104_s5","Check before the visit, not after the denial.","Share this with your front desk.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-04"]=("0104","Coverage changes over the holidays. A January eligibility check on every patient prevents weeks of rework.\n\nShare this with your front desk.\n\n"+HT["a"])

cards("0105","AR 101","3 denials to expect in January",[("Coverage terminated","The plan ended or changed on January 1."),("Deductible applied","Patient responsibility rises. PR-1 means the amount went to the deductible."),("No authorization","A new plan may have different prior auth rules.")],"Plan for them now.")
CAPJ["2027-01-05"]=("0105","Three denials that spike every January, and why. Which one hits your desk most?\n\n"+HT["a"])

n=5
cover("0106_s1","CODING 101","How coders stay current each January","The code set changes every year",1,n)
bullets("0106_s2","Know what changed",["The AMA publishes CPT additions, deletions and revisions each year","Review the codes your practice uses most"],2,n)
bullets("0106_s3","Update the tools",["Superbills and charge lists","EHR pick lists and favourites"],3,n)
bullets("0106_s4","Watch payer edits",["Payers can be slow to load new codes","Track early-year rejections by code"],4,n)
cta("0106_s5","An old code on a new claim is a denial.","Save this for your coding team.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-06"]=("0106","Every January the CPT code set changes. How coders keep up, and where old codes cause new denials.\n\n"+HT["c"])

single("0107","CODING TIP","Update your superbill.","A paper or electronic superbill with last year's codes will quietly create this year's denials. Review it in the first week of January.")
CAPJ["2027-01-07"]=("0107","A five-minute superbill review in January can prevent months of avoidable denials.\n\n"+HT["c"])

n=5
cover("0108_s1","PATIENT COLLECTIONS","Collect at the visit: 4 steps","Easier now than in 90 days",1,n)
steps("0108_s2","Before and during the visit",[(1,"Verify","Check eligibility and benefits before the appointment."),(2,"Estimate","Share the expected patient cost in plain words."),(3,"Ask","Request payment at check-in or check-out.")],2,n)
steps("0108_s3","After the visit",[(4,"Follow up","Send a clear statement quickly if a balance remains.")],3,n)
bullets("0108_s4","Why it matters",["The longer a balance waits, the less of it gets paid","Patients prefer knowing the cost upfront"],4,n)
cta("0108_s5","Clear estimates build trust.","Save this for your front desk.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-08"]=("0108","Patient balances are easiest to collect at the visit. Four steps that make it routine.\n\n"+HT["p"])

cards("0109","CAREERS IN RCM","What does a credentialing specialist do?",[("Enroll providers","Get new providers approved with each payer."),("Keep profiles current","Update licences, certificates and CAQH profiles."),("Track deadlines","Revalidations and re-credentialing dates.")],"No credentialing, no claims paid.")
CAPJ["2027-01-09"]=("0109","Credentialing is one of the quietest and most important roles in RCM. Here's what the job looks like.\n\n"+HT["j"])

single("0110","WHAT WE VALUE","Consistency beats intensity.","Working the AR list every single day collects more than one heroic week at month end.",dark=True)
CAPJ["2027-01-10"]=("0110","Small daily habits win in revenue cycle work. What's one habit that keeps your AR moving?\n\n"+HT["j"])

n=6
cover("0111_s1","PAYMENT POSTING","CARC vs. RARC","The two codes on every denial",1,n)
code("0111_s2","CARC","Claim Adjustment Reason Code","Explains why the payment was adjusted or denied.",2,n)
code("0111_s3","RARC","Remittance Advice Remark Code","Adds detail about what's missing or what to do next.",3,n)
code("0111_s4","CO-45","Charge exceeds the allowed amount","A contractual adjustment. Write it off, don't bill the patient.",4,n)
code("0111_s5","PR-1","Deductible amount","Patient responsibility. Bill it to the patient.",5,n)
cta("0111_s6","Read both codes before you act.","Save this for posting day.\nFollow @rcm.axis",6,n)
CAPJ["2027-01-11"]=("0111","CARC tells you why. RARC tells you what to do next. Read both before working a denial.\n\nSave this for posting day.\n\n"+HT["a"])

list_single("0112","PAYMENT POSTING","Group codes: who owns the balance?",[("CO","Contractual obligation. The provider adjusts it off."),("PR","Patient responsibility. Bill the patient."),("OA","Other adjustment, not CO or PR."),("PI","Payer-initiated reduction. Review it.")])
CAPJ["2027-01-12"]=("0112","Every adjustment starts with a group code. Know these four and you know who owns the balance.\n\n"+HT["a"])

n=6
cover("0113_s1","AR 101","How to work a denial in 5 steps","A repeatable workflow",1,n)
steps("0113_s2","Understand it",[(1,"Read the codes","CARC, RARC and the group code."),(2,"Find the root cause","Front desk, coding, auth or payer error?")],2,n)
steps("0113_s3","Fix it",[(3,"Correct","Fix the data, code or document."),(4,"Resubmit or appeal","Corrected claim or written appeal, within the deadline.")],3,n)
steps("0113_s4","Stop it",[(5,"Prevent","Log the reason and fix the step that caused it.")],4,n)
bullets("0113_s5","Track it",["Denials by reason, payer and provider","Recovery rate and days to resolve"],5,n)
cta("0113_s6","Fix the claim. Then fix the process.","Save this for your AR team.\nFollow @rcm.axis",6,n)
CAPJ["2027-01-13"]=("0113","Five steps to work any denial, from reading the codes to stopping it from coming back.\n\n"+HT["a"])

single("0114","BENCHMARK","Track your first-pass rate from week one.","The share of claims paid on first submission. Start the year measuring it, and every fix you make will show.")
CAPJ["2027-01-14"]=("0114","Start 2027 by measuring first-pass payment. You can't improve what you don't track.\n\n"+HT["p"])

n=6
cover("0115_s1","MEDICARE 101","Medicare Parts A, B, C and D","Who covers what",1,n)
code("0115_s2","Part A","Hospital insurance","Inpatient stays, skilled nursing, hospice and some home health.",2,n)
code("0115_s3","Part B","Medical insurance","Physician services, outpatient care and many preventive services.",3,n)
code("0115_s4","Part C","Medicare Advantage","Private plans that replace Original Medicare. Bill the plan, not Medicare.",4,n)
code("0115_s5","Part D","Prescription drug coverage","Usually billed by pharmacies, not physician offices.",5,n)
cta("0115_s6","Know the part, bill the right payer.","Save this for your next Medicare claim.\nFollow @rcm.axis",6,n)
CAPJ["2027-01-15"]=("0115","Medicare has four parts, and billing the wrong one is a guaranteed denial. Here's who covers what.\n\n"+HT["p"])

cards("0116","CAREERS IN RCM","4 habits of great remote RCM pros",[("Clear updates","Say what you did, what's pending, what's blocked."),("Clean notes","Anyone can pick up your account tomorrow."),("Steady hours","Be reachable when your team and payers are."),("Own it","Follow every claim until it's paid.")])
CAPJ["2027-01-16"]=("0116","Remote RCM work runs on trust. Four habits that build it fast.\n\n"+HT["j"])

single("0117","WHY RCM MATTERS","Every paid claim is a practice that stays open.","Revenue cycle work keeps clinics staffed, doors open and patients cared for. It matters more than it looks.",dark=True)
CAPJ["2027-01-17"]=("0117","Behind every paid claim is a practice that can keep caring for patients. That's why RCM work matters.\n\n"+HT["j"])

n=5
cover("0118_s1","APPEALS","What every appeal letter needs","Make it easy to say yes",1,n)
bullets("0118_s2","Identify the claim",["Patient name, member ID, claim number, date of service","The denial reason you're appealing"],2,n)
bullets("0118_s3","Make the case",["Why the denial is wrong, in plain words","Records, auth or policy that support it"],3,n)
bullets("0118_s4","Beat the clock",["Check the payer's appeal deadline first","Keep proof of when you sent it"],4,n)
cta("0118_s5","Short, specific, supported.","Save this for your next appeal.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-18"]=("0118","A strong appeal letter is short, specific and supported. What every one needs.\n\n"+HT["a"])

list_single("0119","DEADLINES","Timely filing vs. appeal deadline",[("Timely filing","How long you have to send the first claim. Medicare: 12 months from the date of service."),("Appeal deadline","How long you have to dispute a decision. Medicare redetermination: 120 days from the initial determination.")],"Two different clocks. Track both, for every payer.")
CAPJ["2027-01-19"]=("0119","Two deadlines, often confused. Miss either one and the money is usually gone.\n\n"+HT["a"])

n=5
cover("0120_s1","CREDENTIALING","Keep your CAQH profile current","A stale profile can stop payments",1,n)
bullets("0120_s2","Re-attest on time",["CAQH ProView asks providers to re-attest every 120 days","Set a reminder for every provider"],2,n)
bullets("0120_s3","Keep documents fresh",["Licences, DEA, board certificates, malpractice","Upload renewals before they expire"],3,n)
bullets("0120_s4","Authorize payers",["Grant access to every payer you're enrolling with"],4,n)
cta("0120_s5","Current profile, fewer surprises.","Share this with your credentialing team.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-20"]=("0120","Payers rely on CAQH. An expired attestation or document can delay enrollment and payments.\n\n"+HT["cr"])

single("0121","AR TIP","Underpayments hide in the allowed amount.","Compare what the payer allowed with your contracted rate. If they don't match, it's money you can recover.")
CAPJ["2027-01-21"]=("0121","A paid claim isn't always a correctly paid claim. Check the allowed amount against the contract.\n\n"+HT["a"])

n=5
cover("0122_s1","CODING 101","Medical necessity in 3 rules","Link the why to the what",1,n)
bullets("0122_s2","Match the codes",["The ICD-10 diagnosis must support the CPT service","Code to the highest specificity"],2,n)
bullets("0122_s3","Know the policy",["Medicare uses national and local coverage determinations (NCDs and LCDs)","Commercial payers publish their own policies"],3,n)
bullets("0122_s4","Document it",["The note must show why the service was needed"],4,n)
cta("0122_s5","No necessity, no payment.","Save this for your coding team.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-22"]=("0122","Medical necessity denials start with a mismatch between the diagnosis and the service. Three rules to prevent them.\n\n"+HT["c"])

cards("0123","CAREERS IN RCM","Your first 90 days as an AR caller",[("Days 1-30","Learn the payers, portals and denial codes."),("Days 31-60","Work your list daily and take clean notes."),("Days 61-90","Spot patterns and suggest fixes.")],"Curiosity turns callers into specialists.")
CAPJ["2027-01-23"]=("0123","Starting in AR this year? Here's what a strong first 90 days looks like.\n\n"+HT["j"])

single("0124","ABOUT RCMAXIS","Built for specialty practices.","Specialty billing has its own codes, rules and payers. We focus on it so practices can focus on patients.",dark=True)
CAPJ["2027-01-24"]=("0124","Why RCMAXIS focuses on US specialty practices: different codes, different rules, different denials.\n\n#rcmaxis "+HT["p"])

n=5
cover("0125_s1","PATIENT BALANCES","Patient statements that get paid","Clear beats clever",1,n)
bullets("0125_s2","Make it clear",["Show what insurance paid and why the patient owes","Use plain words, not codes"],2,n)
bullets("0125_s3","Make it easy",["Offer online, phone and card payment","Show one clear due date"],3,n)
bullets("0125_s4","Follow up",["Send on a steady schedule","Offer a payment plan before the balance ages"],4,n)
cta("0125_s5","Confusing bills don't get paid.","Save this for your billing team.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-25"]=("0125","A patient who understands the bill is far more likely to pay it. How to make statements clear.\n\n"+HT["p"])

single("0126","BILLING TIP","Good billing protects patients too.","Accurate claims mean patients are charged correctly, covered fully and never surprised by a bill they didn't owe.")
CAPJ["2027-01-26"]=("0126","Accurate billing isn't only about revenue. It protects patients from bills they shouldn't get.\n\n"+HT["p"])

n=5
cover("0127_s1","TELEHEALTH","Telehealth billing basics","Where the patient is matters",1,n)
code("0127_s2","POS 10","Telehealth with the patient at home","Used when the patient joins from their home.",2,n)
code("0127_s3","POS 02","Telehealth with the patient somewhere else","For example, at another facility.",3,n)
bullets("0127_s4","Check each payer",["Modifier rules differ by payer","Audio-only rules differ too"],4,n)
cta("0127_s5","Read the payer's telehealth policy first.","Save this for your next telehealth claim.\nFollow @rcm.axis",5,n)
CAPJ["2027-01-27"]=("0127","Telehealth claims depend on where the patient is and what the payer allows. The basics to get right.\n\n"+HT["c"])

cards("0128","CLAIM CHECK","Clean claim checklist",[("Patient","Name, DOB and member ID match the card."),("Coverage","Eligibility verified for the date of service."),("Codes","Diagnosis supports the service, modifiers correct."),("Auth","Authorization number on the claim if required.")])
CAPJ["2027-01-28"]=("0128","Four checks before every claim goes out. Which one catches the most errors at your desk?\n\n"+HT["a"])

n=7
cover("0129_s1","JANUARY RECAP","5 lessons from January","Save this one",1,n)
code("0129_s2","1","Re-verify every patient in January","Coverage changes over the holidays.",2,n)
code("0129_s3","2","Collect at the visit","Deductibles reset, so balances are higher early in the year.",3,n)
code("0129_s4","3","Update your codes","Old codes on new claims cause denials.",4,n)
code("0129_s5","4","Read CARC, RARC and group codes","They tell you who owns the balance and what to do.",5,n)
code("0129_s6","5","Track two deadlines","Timely filing and appeals.",6,n)
cta("0129_s7","Which lesson will you use first?","Tell us below.\nFollow @rcm.axis",7,n)
CAPJ["2027-01-29"]=("0129","January in five lessons. Save this and share it with your team.\n\n"+HT["p"])

single("0130","CAREERS","Getting ready for 2027 roles?","Learn the basics on this page, practise reading EOBs and denial codes, and follow @rcm.axis to hear first when hiring opens.",dark=True)
CAPJ["2027-01-30"]=("0130","Hiring at RCMAXIS opens in 2027. The best way to prepare: learn the basics we share here every day.\n\n"+HT["j"])
