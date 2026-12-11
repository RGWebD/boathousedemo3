BASE="https://rgwebd.github.io/boathousedemo3/"
NAME="Boathouse Discount Marine"
EMAIL="Summer@BoathouseDiscountMarine.com"
DIRECT="321-302-1114"
SB_URL="https://sadqkipatccvbyqgozvx.supabase.co"
SB_ANON="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNhZHFraXBhdGNjdmJ5cWdvenZ4Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTYwODg1MjMsImV4cCI6MjExMTY2NDUyM30.-UaXClHGla-A8cffm6WoTb1GIh8Pm1PcqZe3WB28cUA"
HOURS=[("Mon","8:30 AM – 5:30 PM"),("Tue","8:30 AM – 5:30 PM"),("Wed","8:30 AM – 5:30 PM"),("Thu","8:30 AM – 5:30 PM"),("Fri","8:30 AM – 5:30 PM"),("Sat","8:30 AM – 5:30 PM"),("Sun","9:00 AM – 5:00 PM")]
LOC={
 "melbourne":dict(slug="melbourne",city="Melbourne",short="MLB",street="557 N. Harbor City Blvd.",zip="32935",phone="(321) 254-2535",tel="+13212542535",lat=28.118122,lng=-80.627959,rating="4.2",count=279,
   dir="https://www.google.com/maps/dir/?api=1&destination=557+N+Harbor+City+Blvd+Melbourne+FL+32935",
   blurb="Our Melbourne store sits on U.S. 1 — Harbor City Boulevard — a short run from the Indian River Lagoon, and it's home to our Five Star, certified service department.",
   service=True),
 "jacksonville":dict(slug="jacksonville",city="Jacksonville",short="JAX",street="5615 Blanding Blvd.",zip="32244",phone="(904) 778-7775",tel="+19047787775",lat=30.246075,lng=-81.7425955,rating="4.4",count=395,
   dir="https://www.google.com/maps/dir/?api=1&destination=5615+Blanding+Blvd+Jacksonville+FL+32244",
   blurb="Our Jacksonville store is on Blanding Boulevard on the Westside, between the St. Johns River ramps and Clay County — and it's where our Beach Boulevard store moved.",
   service=False),
}
BRANDS_SERVICE=["Yamaha","Mercury Outboards","MerCruiser","Honda Outboards","Suzuki Outboards","Volvo Penta Gas Sterndrives","Tohatsu Outboards","MotorGuide Trolling Motors"]
BRANDS_PARTS=["Mercury","Yamaha","Honda","Suzuki","BRP / Johnson / Evinrude","Tohatsu","MerCruiser","Volvo Penta","MotorGuide"]
SUPPLY_CATS=["Anchor & Docking","Cleaning Supplies","Electrical","Lighting","Maintenance & Repairs — Cosmetic","Maintenance & Upkeep — Driveability","Marine Safety Equipment","Plumbing & Ventilation","Seating & Covers","Fishing","Storage & Convenience","Watersports","Marine Lifestyle","Performance Accessories"]
TRAILER_CATS=["Axles","Hubs","Springs","Submersible lighting","Tongue jacks","Winch straps","Trailer guides","Wheels & tires","Trailer brakes","Electrical & wiring","Trailer accessories"]
# service pages: slug, marker no, color, title, short, kicker, intro, items, who, faqs, loc
SERVICES=[
 dict(slug="outboard-service-repair",n=1,c="g",title="Outboard & Sterndrive Service",short="Routine certified service, tune-ups and general repair on outboards and I/Os.",
  intro="Our Melbourne location features a certified, full-service department. We're factory authorized to perform routine certified service, warranty repair or general service on your outboard or I/O — with Master Yamaha and Mercury technicians on the team.",
  items=["Lube and oil changes","Complete tune-ups","Part replacement","Basic service and inspections","Engine service on outboards and I/O sterndrives","Inboard, outboard, sterndrive and jet drive service requests"],
  who=["Seasonal maintenance before a big trip","An engine that's running rough or won't start","Routine service intervals on a newer motor","Getting a long-stored boat back on the water"],
  faqs=[("Which location does service?","Service work is done at our Melbourne store, 557 N. Harbor City Blvd. Both stores stock parts."),("What hours is the service department open?","The service department schedules appointments Monday through Friday. Call (321) 254-2535 to book."),("Which engines do you work on?","Yamaha, Mercury, MerCruiser, Honda, Suzuki, Volvo Penta gas sterndrives, Tohatsu and MotorGuide trolling motors, plus Johnson and Evinrude service requests.")]),
 dict(slug="warranty-repair",n=2,c="r",title="Factory Warranty Repair",short="An authorized warranty center for eight engine and motor brands.",
  intro="We're an authorized repair and warranty center, so covered repairs on your engine can be handled right here in Melbourne instead of shipped off or driven across the state.",
  items=BRANDS_SERVICE,
  who=["A newer engine with a problem that should be covered","Warranty work you'd rather have done locally","Owners who want factory-trained technicians on their motor"],
  faqs=[("Which brands is the warranty center authorized for?","Yamaha, Mercury Outboards, MerCruiser, Honda Outboards, Suzuki Outboards, Volvo Penta gas sterndrives, Tohatsu Outboards and MotorGuide trolling motors."),("Where is warranty work done?","At our Melbourne service department. Call (321) 254-2535 to schedule.")]),
 dict(slug="engine-repowers",n=3,c="g",title="New Engine Repowers",short="Swap a tired motor for a new outboard, installed by our service team.",
  intro="When an old motor has given all it's got, a repower puts new power on the transom you already know. We're an authorized engine dealer, and our Melbourne service department handles new engine repowers.",
  items=["New outboard sales — Yamaha, Mercury, Honda and more","Removing the old engine","Rigging and installing the new motor","Matching controls, gauges and props","Setup and water-ready checks"],
  who=["A hull you love with a worn-out engine","Moving from an old 2-stroke to a modern 4-stroke","More (or less) horsepower for how you really boat"],
  faqs=[("Do you sell outboard motors?","Yes. We're an authorized engine dealer and carry outboard motors; call either store for what's on hand."),("Where is the repower installed?","Repowers are done by our Melbourne service department.")]),
 dict(slug="bottom-jobs",n=4,c="r",title="Bottom Jobs & Bottom Paint",short="Bottom jobs in our service department, and bottom paint on the shelf for DIYers.",
  intro="Salt water is hard on a hull. Our Melbourne service department does bottom jobs, and both stores stock bottom paint, fiberglass materials and the supplies to do it yourself.",
  items=["Bottom jobs in the Melbourne service department","Bottom paint in stock","Fiberglass material and repair supplies","Cosmetic maintenance and repair products","Cleaning supplies for hull and deck"],
  who=["Boats kept in the water at a slip","Hulls with growth or failing old paint","Do-it-yourselfers who want the right paint and advice"],
  faqs=[("Can I buy bottom paint and do it myself?","Yes — bottom paint and fiberglass supplies are stocked at both stores, and the staff can help you pick the right products.")]),
 dict(slug="electronics-installation",n=5,c="g",title="Marine Electronics Installation",short="Electronics installation plus wire, batteries and electrical parts.",
  intro="Our full-service department in Melbourne handles electronics installation, and both stores carry the electrical side of boating — wire, batteries, cables, breakers, lighting and connectors.",
  items=["Electronics installation (Melbourne service)","Marine wire and connectors","Batteries, battery trays and cables","Circuit breakers and switches","Marine and navigation lighting","Shore power supplies"],
  who=["Adding a new fish finder or chartplotter","Rewiring or cleaning up an old electrical system","Replacing batteries and cables"],
  faqs=[("Do you install electronics?","Yes, electronics installation is part of our Melbourne full-service department.")]),
 dict(slug="trailer-repair-parts",n=6,c="r",title="Trailer Repair, Parts & Free Inspection",short="A full trailer department, Continental trailers and a free trailer inspection.",
  intro="We have a full trailer department with everything from axles to springs. Let us do a free inspection on your boat trailer and provide you with the parts you need to safely transport your boat to the water — and we'll gladly provide any trailer services you need.",
  items=TRAILER_CATS+["Aluminum and galvanized parts","Authorized Continental boat trailer dealer"],
  who=["A trailer that's been sitting all season","Lights that quit at the ramp","Bearings, hubs or springs that need replacing","Shopping for a new Continental trailer"],
  faqs=[("Is the trailer inspection really free?","Yes. Bring your boat trailer by and we'll inspect it and tell you what parts you need to safely tow."),("Do you sell new trailers?","We're an authorized dealer for Continental boat trailers, with in-stock trailers."),("Do both stores carry trailer parts?","Yes, both locations carry a large selection of trailer parts.")]),
 dict(slug="oem-parts",n=7,c="g",title="OEM Engine Parts",short="A huge in-stock inventory of OEM parts for every major marine brand.",
  intro="Shop our huge, in-stock inventory of OEM marine engine parts. We provide knowledgeable parts people with tenure and excellent reputations in the marine industry — and if we don't have your part in stock, we'll be happy to order it for you.",
  items=BRANDS_PARTS,
  who=["DIY maintenance and repairs","Hard-to-find parts for older motors","Mechanics who need the right part today"],
  faqs=[("What if you don't have my part?","If it isn't on the shelf, we'll be happy to order it for you."),("Which brands do you carry parts for?","Mercury, Yamaha, Honda, Suzuki, BRP/Johnson/Evinrude, Tohatsu, MerCruiser, Volvo Penta and MotorGuide.")]),
 dict(slug="marine-supplies",n=8,c="r",title="Marine Supplies & Accessories",short="Florida's one-stop shop for boating supplies, from anchors to watersports.",
  intro="Florida's one-stop shop for all your marine supplies. From anchors and dock lines to fishing tackle, safety gear and covers, both stores are stocked deep — at prices that really are discounted.",
  items=SUPPLY_CATS,
  who=["Getting a new boat outfitted","Restocking safety gear before inspection","Fishing tackle, rods and lures","Dock hardware, lines and fenders"],
  faqs=[("Are both stores stocked the same?","Both stores carry marine supplies and parts — same great prices at both locations.")]),
]
REVIEWS=[
 ("Mike Pondiscio","melbourne","Really impressed with the volume and variety of their inventory. It's like west marine and tractor supply had a baby together. Prices are pretty good. Better than I expected."),
 ("Yousef Al-khalifah","melbourne","My boat trailer snapped an axle and from the time Mr. Josh picked up the phone (when I was on roadside confused how to proceed) to when I was checking out with all my new parts and a greater knowledge of the task, they contributed continued to impress."),
 ("Richard Wilder","jacksonville","So much knowledge with the staff. They have all the things I need to do my boat repairs. If they don't have it, they'll get it for you."),
 ("David Ruppel","jacksonville","This place is great! I love a locally owned business with the most helpful and knowledgeable staff ever. All my trailer parts were properly sourced and allowed me to complete my job ahead of time."),
 ("marsrangerr","jacksonville","I've been coming here since moving to the west side of JAX. 6 years and they are the best. Jim has walked me through rebuilding fuel systems, patching fiberglass, even giving me advise when buying a new boat!"),
 ("Ira Himelright","melbourne","Excellent Friendly Customer Service! Super knowledgeable staff. Huge inventory. If they don't have it you probably don't need it!!"),
 ("kaine danielson","jacksonville","Jonathan made sure I got my last minute parts right at closing. Amazing customer service and got me everything I needed to get on the water. Great store great people."),
 ("Randy Lerch","melbourne","They had enough staff that was very friendly and actually wanted to help me find whatever I needed… Boathouse Discount Marine had the best price in the area."),
 ("John Smith","melbourne","I already knew what boat parts I needed but they were very helpful and enthusiastic to help. I looked around their parts area and man they are stocked up. I'll never go anywhere else."),
]
# Area pages: (loc, slug, town, distance phrase, water, unique body paragraphs, services emphasis)
AREAS=[
 ("melbourne","palm-bay","Palm Bay","south of our Melbourne store on U.S. 1","Turkey Creek and the Indian River Lagoon",
  ["Palm Bay is Brevard's biggest city, and a lot of its boaters launch where Turkey Creek meets the Indian River Lagoon. Shallow, grassy lagoon water is tough on lower units, props and trailers that go in and out of brackish water every weekend.",
   "Head north on U.S. 1 and our Melbourne store is the closest full-service stop — OEM parts on the shelf, a trailer department for bearings and lights, and a certified service department for the motor."],
  ["outboard-service-repair","trailer-repair-parts","oem-parts"]),
 ("melbourne","west-melbourne","West Melbourne","just west of downtown Melbourne","the lagoon ramps and the lakes of the upper St. Johns",
  ["West Melbourne boaters go both directions: east to the Indian River Lagoon, or west out U.S. 192 to the freshwater lakes of the upper St. Johns River marsh. That means everything from bass-boat trolling motors to saltwater flats skiffs.",
   "We are a MotorGuide authorized repair center and stock fishing, trolling-motor and saltwater supplies side by side, so one stop on Harbor City Boulevard covers both kinds of trip."],
  ["outboard-service-repair","warranty-repair","marine-supplies"]),
 ("melbourne","satellite-beach","Satellite Beach & the Beaches","across the Eau Gallie and Pineda causeways","the Banana River and the Indian River Lagoon",
  ["Satellite Beach, Indian Harbour Beach and Indialantic sit on the barrier island between the Atlantic and the Banana River. Plenty of island boats live on lifts and canals, where corrosion, bottom growth and tired batteries are a fact of life.",
   "Our Melbourne store is a causeway hop away, with bottom paint, electrical supplies and a service department that handles bottom jobs, electronics installs and repowers."],
  ["bottom-jobs","electronics-installation","engine-repowers"]),
 ("melbourne","rockledge-cocoa","Rockledge & Cocoa","up U.S. 1 along the Indian River","the Indian River and the Cocoa riverfront",
  ["Rockledge and Cocoa run along the west bank of the Indian River, with ramps and riverfront neighborhoods that keep a lot of center consoles and pontoons on trailers.",
   "Come down U.S. 1 to Melbourne for trailer parts, a free trailer inspection, OEM engine parts and certified service on Yamaha, Mercury, Honda, Suzuki and more."],
  ["trailer-repair-parts","oem-parts","warranty-repair"]),
 ("jacksonville","orange-park","Orange Park","south down Blanding Blvd.","the St. Johns River and Doctors Lake",
  ["Orange Park boaters are on the St. Johns River and Doctors Lake, with ramps like Doctors Lake and the river parks a short tow away. Fresh-to-brackish river water means steady maintenance on cooling systems, props and trailer bearings.",
   "Blanding Boulevard runs straight from Orange Park to our Jacksonville store, where you'll find OEM engine parts, trailer parts and a deep marine supply floor."],
  ["oem-parts","trailer-repair-parts","marine-supplies"]),
 ("jacksonville","middleburg","Middleburg","down Blanding Blvd. in Clay County","Black Creek and the lakes of Clay County",
  ["Middleburg is Black Creek country, with Clay County lakes like Kingsley a short drive south. It's jon boats, bass boats and pontoons — trolling motors, small outboards and trailers that see a lot of dirt roads.",
   "Blanding Boulevard brings you straight to our Jacksonville store for trailer parts and wheels, trolling motor parts, small-engine OEM parts and fishing gear."],
  ["trailer-repair-parts","oem-parts","marine-supplies"]),
 ("jacksonville","fleming-island","Fleming Island","across Doctors Lake via U.S. 17","the St. Johns River and Doctors Lake",
  ["Fleming Island sits between Doctors Lake and the St. Johns River, so plenty of households here keep a boat on a lift or in the driveway for river days and runs north toward downtown.",
   "Our Blanding Boulevard store stocks the dock hardware, lines, fenders, electrical and safety equipment river boaters go through, plus OEM parts for the motor."],
  ["marine-supplies","oem-parts","trailer-repair-parts"]),
 ("jacksonville","westside","Westside Jacksonville","right in the neighborhood","the Ortega and St. Johns rivers",
  ["Our Jacksonville store is on the Westside, near Wesconnett and Ortega — the side of town where customers have been coming in for years, from little flat-bottom metal boats to offshore four-strokes.",
   "When the Beach Boulevard store moved, it moved here to 5615 Blanding Blvd. — so this is the Jacksonville store for parts, trailer supplies and marine accessories."],
  ["oem-parts","marine-supplies","trailer-repair-parts"]),
]
PHOTOS=[("jax-storefront","Jacksonville storefront on Blanding Blvd."),("outboards-showroom","Outboard motors on display in the Melbourne showroom"),("melbourne-sales-floor","Inside the Melbourne store"),("mlb-storefront","Melbourne storefront on Harbor City Blvd.")]
GALLERY=[("jax-storefront","Jacksonville storefront on Blanding Blvd.","jacksonville"),("outboards-showroom","Outboard motors on display in the Melbourne showroom","melbourne"),("melbourne-sales-floor","Inside the Melbourne store","melbourne"),("mlb-storefront","Melbourne storefront on Harbor City Blvd.","melbourne"),("tackle-wall","Tackle and lure wall","melbourne"),("rope-spools","Rope and line by the spool","melbourne"),("hardware-fittings","Hardware and fittings aisle","melbourne"),("cleaners-oils","Cleaners, oils and additives on the shelf","melbourne"),("parts-bins","Boxed parts on the shelves","melbourne"),("seating","Boat seats and seating","melbourne"),("jon-boats","Aluminum jon boats stacked outside","jacksonville"),("honda-outboards","Honda outboards on display","jacksonville"),("rod-wall","Fishing rod wall","jacksonville"),("life-jackets","Life jackets and safety gear","jacksonville"),("batteries","Marine batteries in stock","jacksonville"),("paint-coatings","Bottom paint and coatings","jacksonville"),("marine-fluids","Marine oils and fluids","jacksonville"),("fasteners","Fasteners and small parts wall","jacksonville"),("store-tackle","Life jackets, rods and tackle on the sales floor",""),("store-rods","Rod racks and supply aisles",""),("store-aisle","Lures, tackle and the store's captain greeting customers","")]
SVC_PHOTO={"outboard-service-repair":("outboards-showroom","Outboard motors on display in the Melbourne showroom","Melbourne"),
"warranty-repair":("cleaners-oils","Cleaners, oils and additives on the shelf","Melbourne service"),
"engine-repowers":("outboards-showroom","Outboard motors on display in the Melbourne showroom","Melbourne"),
"bottom-jobs":("paint-coatings","Bottom paint and coatings on the shelf","Both stores"),
"electronics-installation":("batteries","Marine batteries in stock","Jacksonville"),
"trailer-repair-parts":("jon-boats","Aluminum jon boats stacked outside the Jacksonville store","Jacksonville"),
"oem-parts":("parts-bins","Boxed parts on the shelves","Both stores"),
"marine-supplies":("rope-spools","Rope and line by the spool","Both stores")}
