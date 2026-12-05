# -*- coding: utf-8 -*-
"""Site copy used by build.py. Facts here come from the owner's Airbnb listings, Facebook and Instagram
(see research/). Anything in [BRACKETS ... TBC] still needs the owner's confirmation."""

META_HOME = ("Furnished condo stays at Camella Manors Verdant, Puerto Princesa: studio, one- and two-bedroom units "
             "with pool, gym and parking, 10–15 minutes from the airport. Book direct on WhatsApp.")

_S = 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    'whatsapp': f'<path {_S} d="M3.6 20.4l1.3-4A8.6 8.6 0 1 1 8 19.3z"/><path fill="currentColor" d="M9.1 7.7c.2-.4.4-.4.7-.4h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.5.7c-.1.2-.2.3 0 .6.4.8 1 1.5 1.7 2.1.6.5 1.2.8 1.6 1 .2.1.4.1.5-.1l.7-.9c.2-.2.4-.2.6-.1l1.8.9c.2.1.4.2.4.4 0 .5-.1 1.1-.6 1.6-.5.5-1.4.8-2.3.6-1.1-.2-2.5-.8-3.9-2.1-1.3-1.2-2.1-2.6-2.4-3.6-.3-1 0-1.9.4-2.4z"/>',
    'facebook': '<path fill="currentColor" d="M13.5 21v-7.5H16l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8v3h2.6V21z"/>',
    'instagram': f'<rect {_S} x="3.5" y="3.5" width="17" height="17" rx="5"/><circle {_S} cx="12" cy="12" r="4"/><circle fill="currentColor" cx="17.2" cy="6.8" r="1.1"/>',
    'threads': f'<path {_S} d="M16.4 11.3c-.4-2.3-2-3.5-4.2-3.5-1.9 0-3.3 1-3.9 1.7M16 11.7c-2.8-.7-6.4 0-6.2 2.3.2 2.4 4.7 2.5 5.7-.3.9-2.4.5-5.1-.8-6.4M19.2 8.4C18 5 15.3 3.5 12 3.5c-4.7 0-7.5 3.2-7.5 8.5s2.8 8.5 7.5 8.5c3.7 0 6.6-2 7.2-5.1.5-2.7-1.2-4.3-3.4-4.2"/>',
    'pinterest': '<path fill="currentColor" d="M12 3a9 9 0 0 0-3.3 17.4c-.1-.7-.1-1.8 0-2.6l1.1-4.6s-.3-.6-.3-1.4c0-1.3.8-2.3 1.7-2.3.8 0 1.2.6 1.2 1.3 0 .8-.5 2-.8 3.1-.2.9.5 1.7 1.4 1.7 1.7 0 2.9-2.2 2.9-4.7 0-1.9-1.3-3.4-3.7-3.4-2.7 0-4.4 2-4.4 4.3 0 .8.2 1.3.6 1.8.2.2.2.3.1.5l-.2.7c0 .2-.2.3-.4.2-1.2-.5-1.8-1.8-1.8-3.3 0-2.5 2.1-5.4 6.2-5.4 3.3 0 5.5 2.4 5.5 5 0 3.4-1.9 6-4.7 6-.9 0-1.8-.5-2.1-1.1l-.6 2.3c-.2.8-.7 1.7-1 2.3A9 9 0 1 0 12 3z"/>',
    'airbnb': f'<path {_S} d="M12 17.4c-1.6-2-3-4.2-3-5.9 0-1.7 1.3-2.7 3-2.7s3 1 3 2.7c0 1.7-1.4 3.9-3 5.9zm0 0c2 2.3 4.2 3.4 5.8 2.6 1.7-.8 1.8-2.7 1-4.7L14.4 5.2C13.9 4.1 13 3.5 12 3.5s-1.9.6-2.4 1.7L5.2 15.3c-.8 2-.7 3.9 1 4.7 1.6.8 3.8-.3 5.8-2.6z"/>',
    'mail': f'<rect {_S} x="3" y="5.5" width="18" height="13" rx="2"/><path {_S} d="M3.6 7l8.4 6 8.4-6"/>',
    'pin': f'<path {_S} d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle {_S} cx="12" cy="10" r="2.3"/>',
    'plane': f'<path {_S} d="M21 15.5l-8-4.5V5a1.5 1.5 0 0 0-3 0v6l-7 4.5V17l7-2v3.5L8 20v1.2l4-1 4 1V20l-2-1.5V15l7 2z" transform="translate(1.5 0) scale(.9)"/>',
    'chat': f'<path {_S} d="M4 5.5h16v11H9.5L5 20.5v-4H4z"/><path {_S} d="M8.5 11h.01M12 11h.01M15.5 11h.01"/>',
    'left': f'<path {_S} d="M15 5l-7 7 7 7"/>',
    'right': f'<path {_S} d="M9 5l7 7-7 7"/>',
    'close': f'<path {_S} d="M6 6l12 12M18 6L6 18"/>',
    'play': '<path fill="currentColor" d="M7 4.5v15l12-7.5z"/>',
    'users': f'<circle {_S} cx="9" cy="8" r="3.2"/><path {_S} d="M3 19.5c.5-3.3 3-5 6-5s5.5 1.7 6 5M15.5 4.9a3.2 3.2 0 0 1 0 6.2M17.5 14.6c2 .6 3.2 2.3 3.5 4.9"/>',
    'door': f'<path {_S} d="M6 21V4.5A1.5 1.5 0 0 1 7.5 3h9A1.5 1.5 0 0 1 18 4.5V21M4 21h16M14.5 12.5h.01"/>',
    'bed': f'<path {_S} d="M3 18.5V6M3 14h18v4.5M21 14v-2.5a3 3 0 0 0-3-3h-7V14"/><circle {_S} cx="7" cy="10.8" r="1.8"/>',
    'bath': f'<path {_S} d="M4 12h16v2.5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM6 12V5.5A2 2 0 0 1 8 3.5c1 0 1.7.6 2 1.5M7 19.5l-1 1.5M17 19.5l1 1.5"/>',
    'balcony': f'<path {_S} d="M3 11h18M4 11v9M8 11v9M12 11v9M16 11v9M20 11v9M3 20h18M7 11V5.5A1.5 1.5 0 0 1 8.5 4h7A1.5 1.5 0 0 1 17 5.5V11"/>',
    'leaf': f'<path {_S} d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15M5 19l7-7"/>',
}

INSIDE = [
    ('Living & kitchen', 'onebed-kitchen', 'Kitchen with sink, rice cooker, kettle and induction cooker',
     ['Air conditioning and Wi-Fi', 'Smart TV (bring your own Netflix login)', 'Induction cooker and rice cooker',
      'Fridge, microwave and kettle', 'Dining set, plates and cookware']),
    ('Bedrooms & balcony', 'onebed-bedroom', 'Bedroom with fresh white linens and a palm-leaf print',
     ['Cotton bed linens', 'Room-darkening curtains', 'Wardrobe and hangers', 'Drying rack for clothes',
      'A balcony in most units']),
    ('Bathroom & welcome', 'twin-bath', 'Bathroom with an arched mirror, sink and towel rack',
     ['Hot and cold shower', 'Bidet', 'Towels', 'Shampoo, conditioner and body soap', 'A one-time welcome kit']),
]

IN_UNIT = ['Air conditioning', 'Wi-Fi', 'Smart TV (Netflix with your own account)', 'Induction cooker and rice cooker',
           'Fridge, microwave and kettle', 'Dining set and cookware', 'Hot and cold shower', 'Towels, shampoo, conditioner and soap',
           'Cotton bed linens', 'One-time welcome kit', 'No washing machine in the unit']

GROUNDS = ['Swimming pool, 7 AM to 9 PM', 'Gym', 'Free parking', 'Gated, with 24/7 security', 'CCTV in common areas',
           'Clubhouse and lounge', 'Elevator', 'Jogging trail', "Children's play park", 'Landscaped gardens',
           'Function hall (paid)', 'Backup generator for essentials']

GROUNDS_PHOTOS = [
    ('grounds-pool', 'The pool at Camella Manors Verdant, framed by gardens and the residential buildings', 'Pool'),
    ('grounds-gym', 'The gym with free weights, a weight bench and windows onto the trees', 'Gym'),
    ('grounds-playground', "The children's play park with swings on a lawn", 'Play park'),
]

DIRECT = [
    'Message the team who look after your unit, directly on WhatsApp',
    'Help arranging airport pickup, tours and car or motorbike rental',
    'Early check-in or late check-out on request, when the unit is free',
    'Long stays welcome',
    '<span class="small">Transfers, tours, rentals and early or late check-out are paid extras.</span>',
]
DIRECT_SHORT = ['A real person on WhatsApp', 'Help with airport pickup and tours', 'Early or late check-out on request']

GALLERY = [
    ('onebed-living', 'One-Bedroom living room with a grey sofa and smart TV'),
    ('grounds-pool', 'The pool, surrounded by gardens and low-rise buildings'),
    ('twin-bedroom', 'Twin-Bed unit with two beds side by side'),
    ('video', 'clip-bedroom', 'A short look at a bedroom with fresh linens and towel swans'),
    ('studio-living', 'Studio Deluxe with bed, sofa and cushions'),
    ('onebed-balcony', 'Balcony view over trees and rooftops'),
    ('fb-bedroom', 'Bedroom with an upholstered bed and a full-length mirror'),
    ('grounds-gym', 'The gym with weights and garden views'),
    ('twobed-bedroom2', 'Second bedroom with a wooden bunk bed'),
    ('studio-dining', 'Dining table set with plates and folded napkins'),
    ('grounds-tower', 'The residential building against a blue sky'),
    ('onebed-bedroom', 'Bedroom with towel swans and a palm-leaf print'),
    ('twin-dining', 'Dining table under brass pendant lights'),
    ('grounds-path', 'Garden path through planted borders'),
    ('twobed-dining', 'Glass dining table with fresh flowers'),
    ('grounds-lounge', 'The clubhouse lounge with cream sofas'),
    ('onebed-kitchen', 'Kitchen with induction cooker and rice cooker'),
    ('grounds-playground', "Children's play park with swings"),
]

# Real Airbnb reviews (research/reviews_attributed.json). Lightly trimmed, never reworded.
REVIEWS = [
    ('Gert', 'Florida, United States', 'June 2025',
     "We had a peaceful and happy stay at Malou's place. She and her assistant, Risse, are kind and helpful. The apartment was neat, clean, modern, and free of clutter. Highly recommended!"),
    ('Mathew', 'Cape Town, South Africa', 'March 2026',
     'The condos are so close to the airport and shopping malls, but also a bit separate from the business of the town. The onsite team (Jessica) was amazing and helped us with all the things we needed, from tours to apartment related requests.'),
    ('Todd', 'Interlochen, MI, United States', 'June 2025',
     'Malou was a great host who was available to answer questions and to offer tips. The property had a guard at the gate and was very safe. The pool and the gym were wonderful.'),
    ('John', 'Plymouth, United Kingdom', 'January 2025',
     'Very nice unit, light, easy access with a lift, balcony perfect for enjoying a leisurely breakfast. Professionally managed by a helpful team.'),
    ('Vito & Daniela', 'Forio, Italy', 'February 2026',
     'The apartment is very nice and well maintained, clean and in a building that is part of a very guarded complex. The Host proved to be very responsive and efficient. The location is convenient for the airport.'),
    ('Amy', 'Kelowna, Canada', 'March 2024',
     'Quiet. Gym and pool were lovely. Helpful staff (big shoutout to Risse who arranged a last minute transport for us). The place itself was clean and comfortable. Fluffy pillows and towels.'),
]

FAQ = [
    ('What time is check-in and check-out?',
     '<p>Check-in is from 2:00 PM and check-out is by 12:00 PM. Early check-in or late check-out can be arranged with 24 hours\' notice, when the unit is free, for an extra fee [EARLY/LATE FEE TBC]. You are welcome to leave your luggage with us if you arrive early.</p>'),
    ('How far is the airport, and how do I get there?',
     '<p>Puerto Princesa International Airport is 4.8 km away, about 10 to 15 minutes by taxi, tricycle or van. We can arrange an airport pickup on request at an extra cost [TRANSFER PRICE TBC].</p>'),
    ('Are the pool, gym and parking included?',
     '<p>Yes. Guests can use the swimming pool (7 AM to 9 PM), the gym and free parking inside the gated community at no extra cost.</p>'),
    ('What happens during a power interruption?',
     '<p>Puerto Princesa has occasional power interruptions. The building has a backup generator, but it only runs limited essentials in common areas, so air conditioning in the unit stops until power returns. We will keep you updated if one is scheduled.</p>'),
    ('How reliable is the Wi-Fi?',
     '<p>Every unit has Wi-Fi, but the connection can be intermittent at times. If you need to work online, we suggest bringing a mobile data backup.</p>'),
    ('Can I have visitors?',
     '<p>Visitors need to be declared to the condo administration in advance, and parties are not allowed. Quiet hours are from 10 PM to 6 AM. Food deliveries are received at the main gate.</p>'),
    ('Are pets allowed?',
     '<p>One small pet is welcome (up to 13 inches at the shoulder and 18 lb), kept in a crate and with a pet diaper, for an extra fee [PET FEE TBC]. Please tell us when you inquire.</p>'),
    ('Is there a security deposit, and how do I pay?',
     '<p>A ₱2,000 security deposit applies. Payment methods for direct bookings: [PAYMENT METHODS TBC]. Down payment: [DOWN PAYMENT TBC].</p>'),
    ('What is the cancellation policy?',
     '<p>[CANCELLATION POLICY TBC]. Bookings made on Airbnb follow the policy shown on the listing.</p>'),
    ('Can I smoke in the unit?',
     '<p>No. Smoking is not allowed inside the units; a ₱12,000 cleaning fee applies if it happens.</p>'),
    ('Is there a washing machine?',
     '<p>The units don\'t have a washing machine. There is a drying rack for clothes, and we can point you to laundry options nearby.</p>'),
    ('Do you take long stays?',
     '<p>Yes, long stays are welcome. Message us with your dates for a quote [MONTHLY RATE TBC].</p>'),
    ('Can you help with tours and rentals?',
     '<p>Yes. We can help arrange Underground River and Honda Bay tours, airport transfers, and car, motorbike or bicycle rental, all at extra cost.</p>'),
    ('Can you add an extra bed?',
     '<p>An extra folding bed is available for a fee [EXTRA BED FEE TBC], subject to the unit\'s guest limit.</p>'),
    ('Who can help if something comes up during my stay?',
     '<p>Building staff are on site 24 hours. For anything about your unit, message us on WhatsApp.</p>'),
]

HOUSE_RULES = [
    'Check-in from 2:00 PM, check-out by 12:00 PM',
    'Quiet hours from 10 PM to 6 AM',
    'No smoking inside the unit (₱12,000 cleaning fee)',
    'No parties or events',
    'Visitors must be declared to the condo administration in advance',
    'One small pet allowed (up to 13 in at the shoulder, 18 lb), crated and with a diaper, for a fee [PET FEE TBC]',
    'Pool hours are 7 AM to 9 PM',
    'Food deliveries are received at the main gate',
    'A ₱2,000 security deposit applies',
    'Please follow the building rules of Camella Manors Verdant',
]

GOOD_TO_KNOW = [
    'Check-in from 2:00 PM, check-out by 12:00 PM',
    'Quiet hours 10 PM to 6 AM; no parties',
    'No smoking inside (₱12,000 cleaning fee)',
    'Visitors must be declared to the condo administration',
    '₱2,000 security deposit',
    'Wi-Fi can be intermittent; the backup generator covers common areas only',
]

SCHEMA_AMENITIES = ['Air conditioning', 'Wi-Fi', 'Kitchen', 'Outdoor swimming pool', 'Fitness center', 'Free parking',
                    '24-hour security', 'Elevator', "Children's playground", 'Balcony']

ARTICLES = [
    {
        'slug': 'underground-river', 'category': 'Day trip', 'date': 'December 2026', 'read': 3,
        'title': 'The Underground River: what to know before you go',
        'dek': 'Permits, travel time and what to pack for a day at the Puerto Princesa Subterranean River.',
        'image': 'stock-underground-river',
        'image_alt': 'Visitors in life jackets at the wooden steps to the Puerto Princesa Underground River',
        'lead': "Gliding by paddle boat into a dark limestone cave, with only a lamp to light the rock above, is the day trip most guests come to Puerto Princesa for. Here's how to plan it.",
        'sections': [
            ('why', 'Why it is worth the early start',
             '<p>The Puerto Princesa Subterranean River runs for more than 8 kilometres underground before it meets the sea. It sits inside a national park that is listed as a UNESCO World Heritage Site. The paddle-boat tour takes you into the first stretch of the cave, past tall chambers and rock formations, in about 45 minutes.</p>'),
            ('getting-there', 'Getting there',
             '<p>The river starts near Sabang, on the west coast, roughly two hours by road from the city. Most guests join a day tour with a van pickup in the morning. From Sabang wharf a bangka boat takes you along the coast to the cave entrance, then you switch to a paddle boat with a guide.</p>'),
            ('permits', 'Permits and booking',
             '<p>Visitor numbers are limited each day, and every visitor needs an entry permit. Book a few days ahead, and earlier in the busy season. Tour operators arrange the permit for you; we can help you book one when you stay with us [TOUR PRICE TBC].</p>'),
            ('pack', 'What to pack',
             '<ul><li>Light clothes and comfortable sandals</li><li>Sunscreen, insect repellent and water</li><li>A dry bag or pouch for your phone</li><li>Some cash for fees and lunch in Sabang</li></ul><p class="note">Inside the cave, keep your voice low and your camera flash off. The bats and swiftlets live there.</p>'),
        ],
    },
    {
        'slug': 'honda-bay', 'category': 'Day trip', 'date': 'December 2026', 'read': 3,
        'title': 'Honda Bay: an easy day of island hopping',
        'dek': 'Sandbars, snorkelling and grilled lunch on the islands closest to the city.',
        'image': 'stock-bangka-aerial',
        'image_alt': 'A traditional bangka outrigger boat crossing deep blue water, seen from above',
        'lead': "If the Underground River is the big day out, Honda Bay is the gentle one: short boat rides between small islands, warm shallow water and plenty of time to float.",
        'sections': [
            ('where', 'Where it is',
             '<p>Honda Bay lies on the east side of Puerto Princesa. Island-hopping boats leave from Santa Lucia wharf, north of the city. A typical day tour picks you up in the morning and stops at three islands before heading back in the afternoon.</p>'),
            ('islands', 'The islands',
             '<ul><li><strong>Cowrie Island</strong>: a white-sand beach with shade huts, a good place for lunch.</li><li><strong>Luli Island</strong>: its name comes from <em>lulubog-lilitaw</em>, "sinks and rises", because the sandbar appears and disappears with the tide.</li><li><strong>Starfish Island</strong>: shallow water where starfish rest on the sand. Look, but please leave them in the water.</li><li><strong>Pambato Reef</strong>: a snorkelling stop over coral and fish.</li></ul><p>Stops change with the weather and the tide; your boat crew decides on the day.</p>'),
            ('tips', 'Good to know',
             '<ul><li>Island and environmental fees are paid on the day.</li><li>Bring reef-safe sunscreen, a hat and a light top for the boat.</li><li>Snorkel gear can usually be rented at the wharf or on the islands.</li></ul><p>We can help you book a Honda Bay tour with a pickup from the condo [TOUR PRICE TBC].</p>'),
        ],
    },
    {
        'slug': 'baywalk', 'category': 'Evenings', 'date': 'December 2026', 'read': 2,
        'title': 'Sunset at the Baywalk',
        'dek': 'Where the city comes out in the evening: the bay, the breeze and grilled seafood.',
        'image': 'stock-pp-sunset',
        'image_alt': 'The sun setting over calm water in Puerto Princesa under an orange sky',
        'lead': "When the heat of the day lifts, Puerto Princesa heads for the water. The Baywalk is where you'll find families, joggers and the best seat for the sunset.",
        'sections': [
            ('what', 'What it is',
             '<p>The Baywalk is a long promenade along Puerto Princesa Bay, in the old part of the city. In the late afternoon it fills with people walking, children playing and friends sharing snacks by the sea wall.</p>'),
            ('when', 'When to go',
             '<p>Sunset in Puerto Princesa is between about 5:30 and 6:30 PM, depending on the month. Arrive a little before, walk the length of the bay, and stay on for dinner as the lights come on.</p>'),
            ('nearby', 'Nearby',
             '<p>Puerto Princesa Cathedral and Plaza Cuartel, a World War II memorial site, are a short walk from the bay, so you can easily pair them in one late-afternoon outing.</p>'),
            ('getting-there', 'Getting there from Bancao-Bancao',
             '<p>A tricycle or taxi into the city centre takes about 10 minutes from the condo, depending on traffic. Tricycles are easy to find for the ride back; agree on the fare before you set off.</p>'),
        ],
    },
    {
        'slug': 'where-to-eat', 'category': 'Food', 'date': 'December 2026', 'read': 3,
        'title': 'Where to eat in Puerto Princesa',
        'dek': 'Chaolong for breakfast, seafood by the water and what to bring home.',
        'image': 'stock-filipino-table',
        'image_alt': 'A table of Filipino home cooking: fried fish, vegetables and rice',
        'lead': "Puerto Princesa eats well: fresh fish from the bay, a noodle soup you won't find anywhere else, and a few long-loved restaurants worth the trip.",
        'sections': [
            ('chaolong', 'Start with chaolong',
             '<p>Chaolong is the city\'s own noodle soup: rice noodles in a beef broth, often served with a bread roll on the side. It came from the Vietnamese community who settled in Puerto Princesa from the late 1970s, and it is now a local breakfast favourite, sold in small chaolong houses around the city.</p>'),
            ('seafood', 'Seafood by the water',
             '<ul><li><strong>Kalui Restaurant</strong>: known for seafood set meals in a relaxed wooden house, where guests leave their shoes at the door. Worth booking for dinner.</li><li><strong>Badjao Seafront Restaurant</strong>: a restaurant built over the water among the mangroves.</li><li><strong>Kinabuch\'s Grill &amp; Bar</strong>: a lively local favourite for grilled dishes and adventurous plates.</li></ul><p class="note">Opening hours and menus change, so check before you go.</p>'),
            ('home', 'Close to home',
             '<p>Plenty of our guests cook in their unit. There are small stores and a bakery near the community for the basics, and the city\'s malls are a short ride away for a bigger shop.</p>'),
            ('pasalubong', 'Something to take home',
             '<p>For <em>pasalubong</em>, gifts for family back home, guests like the dried seafood at the city market and Palawan cashew nuts.</p>'),
        ],
    },
]

PRIVACY = '''
<p class="lead">This website is a simple information site for Palawan Staycation, managed by Desert Eagles Property Management. We try to collect as little as possible.</p>
<h2>What this website collects</h2>
<p>Nothing is stored on this website. When you use the inquiry form, your details (name, dates, number of guests, unit and message) are placed into a WhatsApp message or an email on your own device. Nothing is sent until you press send in WhatsApp or your email app.</p>
<h2>When you contact us</h2>
<p>When you message us on WhatsApp ({wa}) or by email ({email}), we receive what you send and your phone number or email address. We use these only to answer your inquiry and manage your stay, and we keep them only as long as needed for that and for our legal and accounting records.</p>
<h2>Cookies and tracking</h2>
<p>This website does not use analytics, advertising or tracking cookies. Fonts, images and videos are served from this website. The map in the Location section is provided by Google Maps, which may set its own cookies when it loads; see Google's privacy policy for details.</p>
<h2>Bookings on other platforms</h2>
<p>If you book through Airbnb or another platform, that platform's own privacy policy applies to the details you give them.</p>
<h2>Your rights</h2>
<p>Under the Philippine Data Privacy Act of 2012, you can ask to see, correct or delete the personal information we hold about you. Email {email} and we will respond as soon as we can.</p>
'''
