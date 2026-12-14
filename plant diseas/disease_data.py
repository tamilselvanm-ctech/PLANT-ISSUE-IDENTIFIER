"""
Disease Knowledge Base & Metadata for Plant Disease Recognition System
Contains all 38 classes from the PlantVillage Dataset with rich agronomic guidance.
"""

DISEASE_CLASSES = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Blueberry___healthy',
    'Cherry_(including_sour)___Powdery_mildew',
    'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn_(maize)___Common_rust_',
    'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

DISEASE_INFO = {
    'Apple___Apple_scab': {
        'crop': 'Apple',
        'condition': 'Apple Scab',
        'is_healthy': False,
        'pathogen': 'Fungus (Venturia inaequalis)',
        'severity': 'Moderate to High',
        'summary': 'A severe fungal disease causing olive-green to black velvety spots on leaves and fruit, leading to defoliation and unmarketable fruit.',
        'symptoms': [
            'Dull olive-green or dark velvety lesions on leaf surfaces',
            'Leaves curl, become distorted, and drop prematurely',
            'Cork-like scabby patches on fruit surface',
            'Premature leaf fall reducing tree vigor'
        ],
        'organic_treatment': [
            'Spray certified copper or sulfur fungicides at bud break',
            'Apply potassium bicarbonate or neem oil extract on early signs',
            'Rake and compost or destroy fallen infected autumn leaves'
        ],
        'chemical_treatment': [
            'Captan or Mancozeb protective sprays during wet periods',
            'Myclobutanil or Difenoconazole systemic fungicides at petal fall'
        ],
        'prevention': [
            'Plant scab-resistant cultivars such as Honeycrisp, Liberty, or Enterprise',
            'Prune tree canopy annually to facilitate rapid leaf drying and sunlight penetration',
            'Avoid overhead sprinkler irrigation'
        ]
    },
    'Apple___Black_rot': {
        'crop': 'Apple',
        'condition': 'Black Rot',
        'is_healthy': False,
        'pathogen': 'Fungus (Diplodia seriata)',
        'severity': 'High',
        'summary': 'Causes frog-eye leaf spots, limb cankers, and firm, dark brown or black concentric rotting on maturing apples.',
        'symptoms': [
            'Frog-eye leaf spots (small purple specks enlarging into circles with tan centers)',
            'Firm black rot on fruit starting near calyx end',
            'Sunken reddish-brown cankers on bark and branches'
        ],
        'organic_treatment': [
            'Liquid copper formulations applied during dormancy',
            'Prune mummified fruit and infected twigs 6 inches below cankers'
        ],
        'chemical_treatment': [
            'Captan, Thiophanate-methyl, or Fludioxonil applications',
            'Strobilurin fungicides (e.g., Flint Extra)'
        ],
        'prevention': [
            'Remove all mummified apples and pruned deadwood immediately',
            'Prevent bark wounds from pruning shears or insects',
            'Maintain optimal tree nutrition to avoid stress'
        ]
    },
    'Apple___Cedar_apple_rust': {
        'crop': 'Apple',
        'condition': 'Cedar Apple Rust',
        'is_healthy': False,
        'pathogen': 'Fungus (Gymnosporangium juniperi-virginianae)',
        'severity': 'Moderate',
        'summary': 'Requires two hosts: apple trees and Eastern red cedar (juniper). Leaves develop brilliant yellow-orange spots with fungal cups beneath.',
        'symptoms': [
            'Bright yellow-orange spots on the upper leaf surface',
            'Small tube-like projections (aecia) on the underside of leaves',
            'Infected leaves drop early in midsummer',
            'Yellowish lesions on calyx end of fruit'
        ],
        'organic_treatment': [
            'Sulfur dust or wettable sulfur applied before rain events in spring',
            'Remove nearby wild juniper or cedar galls if feasible'
        ],
        'chemical_treatment': [
            'Myclobutanil (Immunox) or Propiconazole applied from pink bud through petal fall',
            'Mancozeb early-season applications'
        ],
        'prevention': [
            'Eradicate cedar/juniper trees within 1 to 2 miles where possible',
            'Choose rust-resistant apple varieties like Prima, Priscilla, or Freedom',
            'Time fungicide sprays to coincide with orange spore horn development on cedars'
        ]
    },
    'Apple___healthy': {
        'crop': 'Apple',
        'condition': 'Healthy Apple Foliage',
        'is_healthy': True,
        'pathogen': 'None (Plant is in optimal vigor)',
        'severity': 'None',
        'summary': 'Vibrant, glossy foliage with intact venation, uniform chlorophyll distribution, and no visible lesions or fungal sporulation.',
        'symptoms': ['Clean green foliage', 'Normal cuticle thickness', 'Active photosynthesis'],
        'organic_treatment': ['Continue regular balanced compost and mulch application.'],
        'chemical_treatment': ['No chemical interventions needed.'],
        'prevention': ['Regular orchard scouting, adequate drip irrigation, and balanced fertilization.']
    },
    'Blueberry___healthy': {
        'crop': 'Blueberry',
        'condition': 'Healthy Blueberry Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Healthy blueberry leaf showing optimal acid-soil response, clean margins, and vibrant green color.',
        'symptoms': ['Rich green leaves', 'Consistent leaf shape', 'No rust or leaf spot'],
        'organic_treatment': ['Maintain soil pH between 4.5 and 5.2 with pine bark or elemental sulfur.'],
        'chemical_treatment': ['No treatment needed.'],
        'prevention': ['Avoid alkaline water and protect roots with pine mulch.']
    },
    'Cherry_(including_sour)___Powdery_mildew': {
        'crop': 'Cherry',
        'condition': 'Powdery Mildew',
        'is_healthy': False,
        'pathogen': 'Fungus (Podosphaera clandestina)',
        'severity': 'Moderate',
        'summary': 'Produces talcum powder-like fungal patches on cherry leaves and young shoots, curling leaves upward.',
        'symptoms': [
            'White powdery fungal mycelium on lower and upper leaf surfaces',
            'Young leaves become distorted, folded, and blistered',
            'Stunted terminal shoot growth and poor fruit development'
        ],
        'organic_treatment': [
            'Potassium bicarbonate sprays (MilStop or Kaligreen)',
            'Neem oil or horticultural light mineral oils',
            'Bacillus subtilis bio-fungicide (Serenade)'
        ],
        'chemical_treatment': [
            'Myclobutanil, Fenbuconazole, or Tebuconazole',
            'Rotate FRAC group fungicides to avoid resistance'
        ],
        'prevention': [
            'Prune to increase sunlight and air circulation within tree crowns',
            'Scout early spring terminal growth before spores spread',
            'Avoid excessive nitrogen fertilizer causing tender flush growth'
        ]
    },
    'Cherry_(including_sour)___healthy': {
        'crop': 'Cherry',
        'condition': 'Healthy Cherry Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Intact, smooth cherry leaves with vibrant green coloration and sturdy petiole attachment.',
        'symptoms': ['Healthy leaf blades', 'No mildew or leaf spot', 'Good shoot vigor'],
        'organic_treatment': ['Balanced organic fertilization.'],
        'chemical_treatment': ['No chemical spray required.'],
        'prevention': ['Annual pruning and regular inspection for shot-hole or mildew.']
    },
    'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot': {
        'crop': 'Corn (Maize)',
        'condition': 'Gray Leaf Spot',
        'is_healthy': False,
        'pathogen': 'Fungus (Cercospora zeae-maydis)',
        'severity': 'High',
        'summary': 'One of the most destructive corn foliar diseases, characterized by rectangular lesions bounded strictly by leaf veins.',
        'symptoms': [
            'Small tan spots with yellow halos expanding into long rectangular gray-tan lesions',
            'Lesions restricted within leaf veins giving blocky rectangular shapes',
            'Extensive leaf blighting and stalk lodging under high humidity'
        ],
        'organic_treatment': [
            'Crop rotation away from corn for at least 2 consecutive seasons',
            'Deep tillage of infested crop debris into soil to hasten decomposition'
        ],
        'chemical_treatment': [
            'Azoxystrobin + Propiconazole (Quilt Xcel) at VT-R1 growth stage',
            'Pyraclostrobin (Headline AMP) or Trifloxystrobin'
        ],
        'prevention': [
            'Plant gray leaf spot resistant corn hybrids',
            'Maintain optimal plant population to avoid dense, humid microclimates',
            'Avoid continuous corn planting on no-till fields'
        ]
    },
    'Corn_(maize)___Common_rust_': {
        'crop': 'Corn (Maize)',
        'condition': 'Common Rust',
        'is_healthy': False,
        'pathogen': 'Fungus (Puccinia sorghi)',
        'severity': 'Moderate',
        'summary': 'Causes powdery cinnamon-brown pustules on both upper and lower leaf surfaces, reducing photosynthetic capacity.',
        'symptoms': [
            'Oval to elongate golden-brown to dark brown powdery pustules',
            'Pustules erupt on both upper and lower leaf surfaces',
            'Leaves turn chlorotic and desiccate early during severe infestations'
        ],
        'organic_treatment': [
            'Sulfur dust formulations if detected early in sweet corn gardens',
            'Early harvest of sweet corn if pustule coverage exceeds threshold'
        ],
        'chemical_treatment': [
            'Triazole fungicides (Propiconazole, Tebuconazole)',
            'Strobilurin fungicides (Azoxystrobin) applied before tasseling'
        ],
        'prevention': [
            'Select rust-tolerant or resistant hybrid varieties',
            'Early planting to escape high late-season spore flights',
            'Scout lower canopy leaves regularly during humid 60-75°F weather'
        ]
    },
    'Corn_(maize)___Northern_Leaf_Blight': {
        'crop': 'Corn (Maize)',
        'condition': 'Northern Corn Leaf Blight',
        'is_healthy': False,
        'pathogen': 'Fungus (Exserohilum turcicum)',
        'severity': 'High',
        'summary': 'Long, elliptical, cigar-shaped grayish-green to tan lesions that can quickly cause complete leaf desiccation.',
        'symptoms': [
            'Large 1-6 inch cigar-shaped grayish-green or tan lesions',
            'Dark fuzzy fungal spores appearing inside lesions under damp weather',
            'Premature plant death and significant grain weight reduction'
        ],
        'organic_treatment': [
            'Crop rotation with non-host crops (soybean, sorghum, alfalfa)',
            'Burial of residue via clean plowing'
        ],
        'chemical_treatment': [
            'Dual-mode fungicides (e.g., Pyraclostrobin + Fluxapyroxad)',
            'Azoxystrobin or Propiconazole applied at silking if disease is active'
        ],
        'prevention': [
            'Plant hybrids carrying Ht resistance genes',
            'Manage residue carefully in no-till farming',
            'Ensure adequate potassium and balanced soil fertility'
        ]
    },
    'Corn_(maize)___healthy': {
        'crop': 'Corn (Maize)',
        'condition': 'Healthy Corn Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Robust, dark green leaf blades with strong central midribs, optimal chlorophyll content, and high photosynthetic potential.',
        'symptoms': ['Unblemished leaf blades', 'Deep green hue', 'Firm midrib structure'],
        'organic_treatment': ['Maintain balanced nitrogen side-dressing and organic mulch.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Scout weekly during V6 through R2 reproductive stages.']
    },
    'Grape___Black_rot': {
        'crop': 'Grape',
        'condition': 'Black Rot',
        'is_healthy': False,
        'pathogen': 'Fungus (Guignardia bidwellii)',
        'severity': 'High',
        'summary': 'Causes reddish-brown leaf spots with tiny black dots (pycnidia) and shrivels grapes into hard black mummies.',
        'symptoms': [
            'Circular reddish-brown leaf lesions with dark margins and ring of black specks',
            'Infected berries turn brown, soften, and shrivel into black wrinkled mummies',
            'Dark elongated lesions on young shoots and tendrils'
        ],
        'organic_treatment': [
            'Bordeaux mixture or copper hydroxide sprays before bloom',
            'Careful sanitation removing all mummified fruit clusters during winter pruning'
        ],
        'chemical_treatment': [
            'Myclobutanil (Rally 40WSP) or Mancozeb sprays',
            'Kresoxim-methyl or Tebuconazole applications starting at 3-inch shoot stage'
        ],
        'prevention': [
            'Canopy management: shoot thinning and leaf pulling to maximize air movement',
            'Maintain dry microclimate around vine fruit zone',
            'Mow cover crops regularly to lower vineyard relative humidity'
        ]
    },
    'Grape___Esca_(Black_Measles)': {
        'crop': 'Grape',
        'condition': 'Esca (Black Measles)',
        'is_healthy': False,
        'pathogen': 'Complex of Fungi (Phaeoacremonium, Fomitiporia)',
        'severity': 'Severe (Vascular Trunk Disease)',
        'summary': 'Devastating vascular trunk disease causing dramatic "tiger-stripe" interveinal leaf necrosis and dark spots on berries.',
        'symptoms': [
            'Striking "tiger-stripe" pattern: chlorotic and necrotic areas between main leaf veins',
            'Dark purple or brown spots on berries ("measles")',
            'Sudden vine collapse (apoplexy) during hot summer spells'
        ],
        'organic_treatment': [
            'Remedial pruning into healthy green wood followed by wound sealant',
            'Trichoderma-based biocontrol agent applied to winter pruning cuts'
        ],
        'chemical_treatment': [
            'Paint large pruning wounds immediately with Thiophanate-methyl',
            'No curative systemic spray exists once vascular trunk is infected'
        ],
        'prevention': [
            'Delayed pruning or double pruning late in winter when wound susceptibility is lower',
            'Disinfect pruning shears between vines with 70% alcohol or bleach',
            'Replace dead or declining vines with certified virus-free rootstock'
        ]
    },
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {
        'crop': 'Grape',
        'condition': 'Leaf Blight (Isariopsis Leaf Spot)',
        'is_healthy': False,
        'pathogen': 'Fungus (Pseudocercospora vitis / Phaeoisariopsis)',
        'severity': 'Moderate',
        'summary': 'Produces dark brown, irregular or angular necrotic spots that coalesce, causing premature leaf drop late in the season.',
        'symptoms': [
            'Irregular or angular dark brown to black spots on leaves',
            'Faint dark moldy growth on the underside of lesions in humid conditions',
            'Premature leaf senescence leading to delayed berry ripening'
        ],
        'organic_treatment': [
            'Fixed copper sprays after fruit set',
            'Removal and burning of fallen autumn vineyard leaf litter'
        ],
        'chemical_treatment': [
            'Mancozeb, Ziram, or Captan protective sprays',
            'Difenoconazole or Azoxystrobin applications'
        ],
        'prevention': [
            'Improve trellising system for enhanced canopy aeration',
            'Avoid excessive nitrogen fertilization that stimulates overly dense canopies'
        ]
    },
    'Grape___healthy': {
        'crop': 'Grape',
        'condition': 'Healthy Grape Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Lush, palmate grape leaves with clean margins, vibrant green venation, and strong photosynthetic vigor.',
        'symptoms': ['Uniform emerald foliage', 'No chlorosis or interveinal discoloration'],
        'organic_treatment': ['Regular compost tea and seaweed foliar sprays.'],
        'chemical_treatment': ['None required.'],
        'prevention': ['Regular vine canopy maintenance and balanced watering.']
    },
    'Orange___Haunglongbing_(Citrus_greening)': {
        'crop': 'Orange / Citrus',
        'condition': 'Huanglongbing (Citrus Greening)',
        'is_healthy': False,
        'pathogen': 'Bacterium (Candidatus Liberibacter asiaticus) vectored by Asian citrus psyllid',
        'severity': 'Critical / Lethal',
        'summary': 'The most destructive citrus disease globally. Causes asymmetrical blotchy mottle on leaves, root decline, and bitter, lopsided fruit.',
        'symptoms': [
            'Asymmetrical blotchy mottle chlorosis across leaf veins',
            'Yellow shoots ("yellow dragon") standing out in canopy',
            'Small, hard, lopsided green fruit with aborted seeds and bitter taste',
            'Twig dieback and progressive tree decline'
        ],
        'organic_treatment': [
            'Kaolin clay protective coatings to deter psyllid vector',
            'Beneficial predatory wasps (Tamarixia radiata) for psyllid biological control',
            'Foliar nutritional sprays (Zinc, Manganese, Iron, Potassium) to prolong infected tree life'
        ],
        'chemical_treatment': [
            'Systemic neonicotinoids (Imidacloprid) or Pyrethroids targeting citrus psyllids',
            'Trunk injection of oxytetracycline in certified agricultural zones'
        ],
        'prevention': [
            'Plant only certified disease-free nursery stock grown in screenhouses',
            'Quarantine and rapid eradication of infected trees to protect neighbors',
            'Aggressive year-round psyllid population suppression'
        ]
    },
    'Peach___Bacterial_spot': {
        'crop': 'Peach',
        'condition': 'Bacterial Spot',
        'is_healthy': False,
        'pathogen': 'Bacterium (Xanthomonas arboricola pv. pruni)',
        'severity': 'High',
        'summary': 'Causes angular, water-soaked leaf lesions that drop out creating a "shot-hole" look, along with pitted fruit cracks.',
        'symptoms': [
            'Small water-soaked angular spots on leaves turning purple to dark brown',
            'Infected tissue falls out leaving ragged "shot-hole" perforations',
            'Sunken, deep gummy cracking on peach fruit surface'
        ],
        'organic_treatment': [
            'Copper bactericide applications during dormant season through bloom',
            'Biological bactericides containing Bacillus amyloliquefaciens'
        ],
        'chemical_treatment': [
            'Oxytetracycline (Mycoshield) sprays during post-bloom periods',
            'Low-rate copper compounds combined with mancozeb'
        ],
        'prevention': [
            'Select resistant cultivars such as Candor, Clayton, or Belle of Georgia',
            'Plant windbreaks in sandy soils to reduce windblown grit abrasion that creates entry wounds',
            'Avoid high rates of nitrogen fertilizer late in summer'
        ]
    },
    'Peach___healthy': {
        'crop': 'Peach',
        'condition': 'Healthy Peach Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Glossy, lanceolate peach leaves with continuous margins, vibrant green hue, and no shot-hole blemishes.',
        'symptoms': ['Healthy lance-shaped blades', 'Clean leaf surface', 'Firm petioles'],
        'organic_treatment': ['Balanced soil amendments and proper drip irrigation.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Scout for peach tree borer and fungal leaf curl.']
    },
    'Pepper,_bell___Bacterial_spot': {
        'crop': 'Bell Pepper',
        'condition': 'Bacterial Spot',
        'is_healthy': False,
        'pathogen': 'Bacterium (Xanthomonas campestris pv. vesicatoria)',
        'severity': 'High',
        'summary': 'Causes water-soaked, circular to irregular lesions on pepper leaves that turn brown and cause severe defoliation.',
        'symptoms': [
            'Small water-soaked lesions turning dark brown with pale centers',
            'Leaves yellow and drop prematurely, leaving fruit exposed to sunscald',
            'Raised blister-like rough scabs on bell pepper fruit'
        ],
        'organic_treatment': [
            'Fixed copper hydroxide sprays combined with Bacillus subtilis',
            'Soak seeds in hot water (50°C for 25 min) before planting'
        ],
        'chemical_treatment': [
            'Copper-Mancozeb tank mixes for enhanced bactericidal action',
            'Actigard (Acibenzolar-S-methyl) plant defense activator'
        ],
        'prevention': [
            'Use certified pathogen-free pepper seeds and transplants',
            'Disinfect tools and stakes with 10% bleach solution',
            'Employ drip irrigation instead of overhead watering to keep foliage dry'
        ]
    },
    'Pepper,_bell___healthy': {
        'crop': 'Bell Pepper',
        'condition': 'Healthy Bell Pepper Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Deep green bell pepper leaves showing strong turgor pressure, clean margins, and active vegetative growth.',
        'symptoms': ['Uniform deep green foliage', 'No bacterial or viral stunting'],
        'organic_treatment': ['Organic fish emulsion and compost mulching.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Adequate calcium nutrition and steady soil moisture to avoid blossom end rot.']
    },
    'Potato___Early_blight': {
        'crop': 'Potato',
        'condition': 'Early Blight',
        'is_healthy': False,
        'pathogen': 'Fungus (Alternaria solani)',
        'severity': 'Moderate to High',
        'summary': 'Characterized by distinctive "target board" concentric brown rings on older lower leaves, moving upward.',
        'symptoms': [
            'Brown-black circular lesions with concentric rings ("target board" pattern)',
            'Yellow chlorotic halos surrounding leaf spots',
            'Lower mature leaves dry up and cling to the plant stem',
            'Dark sunken dry rot on potato tubers'
        ],
        'organic_treatment': [
            'Copper octanoate or copper sulfate foliar sprays',
            'Serenade (Bacillus subtilis) bio-fungicide',
            'Remove and destroy infected lower leaves early'
        ],
        'chemical_treatment': [
            'Chlorothalonil (Bravo) or Mancozeb protective sprays',
            'Difenoconazole or Boscalid systemic treatments'
        ],
        'prevention': [
            'Plant certified certified disease-free seed tubers',
            'Maintain optimal nitrogen levels (stressed plants are vulnerable to Alternaria)',
            'Practice a minimum 3-year crop rotation without solanaceous crops'
        ]
    },
    'Potato___Late_blight': {
        'crop': 'Potato',
        'condition': 'Late Blight',
        'is_healthy': False,
        'pathogen': 'Oomycete (Phytophthora infestans)',
        'severity': 'Extreme (Historical Irish Famine Pathogen)',
        'summary': 'Rapidly spreading water-soaked dark lesions with white moldy spore rings on leaf undersides; can destroy entire fields within days in cool, wet weather.',
        'symptoms': [
            'Large water-soaked dark green to purplish-black lesions on leaves and stems',
            'Delicate white fungal-like growth visible on the underside of lesions under high humidity',
            'Rapid plant collapse, foul odor, and dry brown rotting tubers'
        ],
        'organic_treatment': [
            'Prophylactic copper hydroxide or copper oxychloride applications',
            'Immediate destruction and disposal of infected plants (do not compost)'
        ],
        'chemical_treatment': [
            'Mefenoxam / Metalaxyl systemic fungicides (where resistance is not present)',
            'Mandipropamid (Revus), Fluopicolide (Presidio), or Cymoxanil'
        ],
        'prevention': [
            'Destroy all cull piles of potatoes before spring planting',
            'Plant certified late-blight-free seed potatoes and resistant varieties (e.g., Defender, Elba)',
            'Monitor regional late-blight alert forecasts closely during cool, rainy weather'
        ]
    },
    'Potato___healthy': {
        'crop': 'Potato',
        'condition': 'Healthy Potato Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Lush, compound potato leaves with vibrant green leaflets, healthy stems, and active tuber development.',
        'symptoms': ['Clean compound leaflets', 'Absence of blight lesions', 'Strong stem turgor'],
        'organic_treatment': ['Hilling soil with compost and straw mulch.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Regular scouting for Colorado potato beetle and blight forecasting.']
    },
    'Raspberry___healthy': {
        'crop': 'Raspberry',
        'condition': 'Healthy Raspberry Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Pinnate raspberry leaves with serrated margins, white-silver undersides, and vigorous cane growth.',
        'symptoms': ['Healthy serrated leaflets', 'No cane blight or rust', 'Strong primocane development'],
        'organic_treatment': ['Composted manure and woodchip mulch.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Thin canes annually to maximize sun and air penetration.']
    },
    'Soybean___healthy': {
        'crop': 'Soybean',
        'condition': 'Healthy Soybean Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Trifoliate soybean leaves with uniform green color, healthy nodules on root systems, and strong pod set.',
        'symptoms': ['Trifoliate green leaflets', 'No rust or frog-eye spots', 'Optimal canopy closure'],
        'organic_treatment': ['Inoculation with Bradyrhizobium japonicum for nitrogen fixation.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Rotate with corn or small grains and ensure well-drained soils.']
    },
    'Squash___Powdery_mildew': {
        'crop': 'Squash',
        'condition': 'Powdery Mildew',
        'is_healthy': False,
        'pathogen': 'Fungus (Podosphaera xanthii / Erysiphe cichoracearum)',
        'severity': 'Moderate to High',
        'summary': 'Powdery white fungal spots that expand and cover entire squash leaves and stems, causing premature leaf yellowing and sunscalded squash.',
        'symptoms': [
            'White talc-like powdery fungal spots on leaf surfaces and petioles',
            'Leaves turn pale yellow, wither, become brown and brittle',
            'Reduced fruit yield, unmarketable squash, and fruit sunscald'
        ],
        'organic_treatment': [
            'Potassium bicarbonate spray (1 tbsp per gallon with mild castile soap)',
            'Neem oil or diluted milk spray (40% milk / 60% water in sunlight)',
            'Sulfur dust applied before temperatures exceed 85°F'
        ],
        'chemical_treatment': [
            'Myclobutanil or Triflumizole systemic fungicides',
            'Boscalid or Cyflufenamid'
        ],
        'prevention': [
            'Select powdery mildew resistant squash cultivars (e.g., Success PM, Romulus)',
            'Space plants generously (3-4 feet apart) to allow air movement',
            'Water at base of hills via soaker hoses'
        ]
    },
    'Strawberry___Leaf_scorch': {
        'crop': 'Strawberry',
        'condition': 'Leaf Scorch',
        'is_healthy': False,
        'pathogen': 'Fungus (Diplocarpon earlianum)',
        'severity': 'Moderate',
        'summary': 'Produces numerous irregular purple to reddish-brown blotches on strawberry leaves; leaves dry up looking scorched by fire.',
        'symptoms': [
            'Small dark purple blotches without white centers',
            'Lesions coalesce causing entire leaf blade to turn brown and curl upwards',
            'Plant vigor and runner production decline sharply'
        ],
        'organic_treatment': [
            'Copper fungicides applied after renovation',
            'Mow and destroy infected strawberry foliage immediately after final harvest'
        ],
        'chemical_treatment': [
            'Captan or Thiram protective fungicides',
            'Thiophanate-methyl sprays'
        ],
        'prevention': [
            'Plant certified disease-free strawberry crowns',
            'Renovate beds promptly after harvest to remove old inoculum',
            'Control weeds to maintain air flow through the berry canopy'
        ]
    },
    'Strawberry___healthy': {
        'crop': 'Strawberry',
        'condition': 'Healthy Strawberry Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Trifoliate glossy green strawberry leaves with serrated margins, sturdy runners, and strong crown formation.',
        'symptoms': ['Glossy green leaflets', 'No scorch or spot lesions', 'Healthy crown development'],
        'organic_treatment': ['Straw mulching around crowns and organic berry fertilizer.'],
        'chemical_treatment': ['None.'],
        'prevention': ['Drip irrigation and annual post-harvest bed renovation.']
    },
    'Tomato___Bacterial_spot': {
        'crop': 'Tomato',
        'condition': 'Bacterial Spot',
        'is_healthy': False,
        'pathogen': 'Bacterium (Xanthomonas vesicatoria / perforans)',
        'severity': 'High',
        'summary': 'Produces tiny water-soaked angular leaf spots with yellow halos that turn brown and necrotic, causing massive leaf drop.',
        'symptoms': [
            'Small, dark, greasy water-soaked spots on leaves and stems',
            'Spots turn brown-black and dry out with yellow halos',
            'Severe leaf defoliation exposing green tomatoes to sunscald',
            'Raised rough scabby blisters on tomato fruits'
        ],
        'organic_treatment': [
            'Copper octanoate or copper hydroxide sprays applied early morning',
            'Bacillus amyloliquefaciens bio-bactericide (Double Nickel)',
            'Treat seeds with 20% bleach solution or hot water (122°F for 25 min)'
        ],
        'chemical_treatment': [
            'Fixed copper + Mancozeb tank mixes',
            'Actigard (Acibenzolar-S-methyl) systemic acquired resistance inducer'
        ],
        'prevention': [
            'Use only certified disease-free seed and transplants',
            'Avoid working in tomato fields when leaves are wet from dew or rain',
            'Sterilize tomato cages and stakes between growing seasons'
        ]
    },
    'Tomato___Early_blight': {
        'crop': 'Tomato',
        'condition': 'Early Blight',
        'is_healthy': False,
        'pathogen': 'Fungus (Alternaria linariae / solani)',
        'severity': 'Moderate to High',
        'summary': 'Classic concentric bullseye target rings on older lower leaves, progressing up the tomato vine causing extensive leaf death.',
        'symptoms': [
            'Dark brown to black spots with concentric rings ("bullseye" target appearance)',
            'Surrounding leaf tissue turns yellow and eventually wilts and drops',
            'Dark leathery sunken cankers at the stem base or fruit stem attachments'
        ],
        'organic_treatment': [
            'Prune off bottom 12 inches of lower foliage to stop soil splash',
            'Copper fungicide or Serenade bio-fungicide applied every 7-10 days',
            'Apply thick straw or plastic mulch under plants to block soil spores'
        ],
        'chemical_treatment': [
            'Chlorothalonil (Daconil) preventive sprays',
            'Difenoconazole, Azoxystrobin (Quadris), or Revus Top'
        ],
        'prevention': [
            'Stake or cage tomato plants securely off the ground',
            'Water exclusively at the soil base using drip lines or watering wands',
            'Rotate tomato crop bed location every 3 years'
        ]
    },
    'Tomato___Late_blight': {
        'crop': 'Tomato',
        'condition': 'Late Blight',
        'is_healthy': False,
        'pathogen': 'Oomycete (Phytophthora infestans)',
        'severity': 'Extreme (Severe Epidemic Risk)',
        'summary': 'Fast-moving devastating disease causing water-soaked greasy gray-green blotches, white sporulation on undersides, and rotten brown fruit.',
        'symptoms': [
            'Large irregular water-soaked pale to dark green lesions on leaves',
            'Fuzzy white fungal-like sporulation on the underside of leaves in humid weather',
            'Greasy dark brown lesions on stems and green tomato fruits',
            'Entire tomato plant collapses and decays rapidly'
        ],
        'organic_treatment': [
            'Copper fungicides applied before rain events as a protective shield',
            'Immediately bag and remove infected plants (do NOT compost on-site)'
        ],
        'chemical_treatment': [
            'Mandipropamid (Revus), Dimethomorph (Forum), or Cymoxanil (Curzate)',
            'Chlorothalonil broad-spectrum protectant'
        ],
        'prevention': [
            'Plant late-blight resistant varieties like Defiant, Mountain Merit, or Plum Regal',
            'Eliminate volunteer potato and tomato plants in early spring',
            'Track regional weather warnings and late blight maps'
        ]
    },
    'Tomato___Leaf_Mold': {
        'crop': 'Tomato',
        'condition': 'Leaf Mold',
        'is_healthy': False,
        'pathogen': 'Fungus (Passalora fulva / Cladosporium fulvum)',
        'severity': 'Moderate (Common in High Tunnels & Greenhouses)',
        'summary': 'Causes pale green to yellow spots on the upper leaf surface with lush olive-green to brownish velvety mold underneath.',
        'symptoms': [
            'Pale yellow or light green blotches on upper leaf surfaces',
            'Dense olive-brown velvety mold on the underside of infected leaves',
            'Older leaves turn brown, wither, and drop prematurely'
        ],
        'organic_treatment': [
            'Copper fungicides applied thoroughly covering the underside of leaves',
            'Potassium bicarbonate foliar sprays'
        ],
        'chemical_treatment': [
            'Chlorothalonil, Mancozeb, or Cyazofamid',
            'Difenoconazole (Inspire Super)'
        ],
        'prevention': [
            'Maximize greenhouse ventilation and lower relative humidity below 85%',
            'Space plants adequately and prune suckers to improve internal air flow',
            'Grow resistant tomato varieties possessing Cf resistance genes'
        ]
    },
    'Tomato___Septoria_leaf_spot': {
        'crop': 'Tomato',
        'condition': 'Septoria Leaf Spot',
        'is_healthy': False,
        'pathogen': 'Fungus (Septoria lycopersici)',
        'severity': 'High',
        'summary': 'Hundreds of small circular spots with gray-white centers and dark brown margins dotted with tiny black fruiting bodies (pycnidia).',
        'symptoms': [
            'Numerous small (1/16 to 1/8 inch) circular spots with dark brown margins and gray centers',
            'Tiny black specks (pycnidia) clearly visible inside the pale centers',
            'Severe lower leaf yellowing and rapid upward defoliation'
        ],
        'organic_treatment': [
            'Copper hydroxide or copper soap sprays on 7-day intervals',
            'Remove and bag heavily spotted lower leaves',
            'Thick organic mulching beneath plants to prevent soil rain splash'
        ],
        'chemical_treatment': [
            'Chlorothalonil or Mancozeb applied upon first spotting',
            'Pyraclostrobin or Azoxystrobin applications'
        ],
        'prevention': [
            'Avoid overhead irrigation; use soaker hoses or drip lines',
            'Sanitize tomato stakes with disinfectant each winter',
            'Practice 3-year crop rotation away from solanaceous plants'
        ]
    },
    'Tomato___Spider_mites Two-spotted_spider_mite': {
        'crop': 'Tomato',
        'condition': 'Two-Spotted Spider Mites',
        'is_healthy': False,
        'pathogen': 'Arachnid Pest (Tetranychus urticae)',
        'severity': 'High (Rapid Population Boom in Hot/Dry Weather)',
        'summary': 'Microscopic sap-sucking arachnids that cause yellow stippling on leaves and spin fine protective silken webbing on leaf undersides.',
        'symptoms': [
            'Fine yellow, white, or bronze stippling / speckling across leaf surface',
            'Fine silky webbing spun beneath leaves and between stem nodes',
            'Leaves turn bronze, dry out, become brittle, and drop off'
        ],
        'organic_treatment': [
            'Insecticidal soap or neem oil spray applied directly to leaf undersides',
            'Release predatory mites (Phytoseiulus persimilis or Neoseiulus californicus)',
            'Strong jet of water on leaf undersides to dislodge colonies'
        ],
        'chemical_treatment': [
            'Abamectin (Agri-Mek) or Bifenazate (Acramite) miticides',
            'Avoid broad-spectrum synthetic pyrethroids which kill beneficial mite predators'
        ],
        'prevention': [
            'Maintain adequate irrigation; drought-stressed plants attract spider mites',
            'Keep surrounding paths weed-free and control dust near garden beds',
            'Regularly inspect undersides of tomato leaves with a 10x hand lens'
        ]
    },
    'Tomato___Target_Spot': {
        'crop': 'Tomato',
        'condition': 'Target Spot',
        'is_healthy': False,
        'pathogen': 'Fungus (Corynespora cassiicola)',
        'severity': 'Moderate to High',
        'summary': 'Causes brown circular lesions with concentric target rings on leaves, stems, and sunken dark lesions on tomato fruit.',
        'symptoms': [
            'Small pinpoint water-soaked lesions enlarging into brown spots with concentric rings',
            'Lesions have faint yellow halos and brittle centers that occasionally fall out',
            'Deep sunken brown lesions on fruit with target-like rings'
        ],
        'organic_treatment': [
            'Copper octanoate protective applications',
            'Prune lower canopy suckers to improve sunlight penetration'
        ],
        'chemical_treatment': [
            'Chlorothalonil, Boscalid, or Fluxapyroxad (Priaxor)',
            'Pyraclostrobin (Cabrio EG)'
        ],
        'prevention': [
            'Stake tomatoes to elevate foliage off wet soil surfaces',
            'Eliminate alternative weed hosts such as wild nightshades',
            'Ensure adequate plant spacing to facilitate rapid morning drying'
        ]
    },
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
        'crop': 'Tomato',
        'condition': 'Tomato Yellow Leaf Curl Virus (TYLCV)',
        'is_healthy': False,
        'pathogen': 'Virus (Begomovirus) transmitted by Silverleaf Whitefly (Bemisia tabaci)',
        'severity': 'Severe to Devastating',
        'summary': 'A devastating viral disease causing extreme upward curling and cup-shaped leaf deformities, severe stunting, and near total flower drop.',
        'symptoms': [
            'Leaves curl sharply upwards like a cup or spoon',
            'Pronounced marginal and interveinal yellowing (chlorosis)',
            'Extreme plant stunting with shortened internodes giving a bushy appearance',
            'Flower abortion and virtually zero marketable fruit production'
        ],
        'organic_treatment': [
            'No cure exists for infected plants; pull and bag plants immediately in sealed plastic',
            'Control whitefly vectors using yellow sticky traps and insecticidal soap / neem oil',
            'Row covers (fine mesh) installed from transplant until flowering'
        ],
        'chemical_treatment': [
            'Systemic insecticides (Dinotefuran, Acetamiprid, or Spirotetramat) for whitefly control',
            'Reflective silver / aluminum mulches to repel whitefly landings'
        ],
        'prevention': [
            'Plant TYLCV-resistant tomato cultivars (e.g., Tycoon, Camaro, Chef’s Choice)',
            'Purchase clean, certified whitefly-free greenhouse transplants',
            'Maintain a host-free fallow window between growing cycles'
        ]
    },
    'Tomato___Tomato_mosaic_virus': {
        'crop': 'Tomato',
        'condition': 'Tomato Mosaic Virus (ToMV)',
        'is_healthy': False,
        'pathogen': 'Virus (Tobamovirus) - mechanically transmitted',
        'severity': 'High (Extremely Stable & Persistent Virus)',
        'summary': 'Causes mottled dark and light green mosaic patterns on leaves, leaf distortion ("fern-like" shoestrings), and internal brown fruit browning.',
        'symptoms': [
            'Alternating light and dark green mosaic / mottled patterns on leaves',
            'Leaf curling, malformation, and "fern-leaf" or "shoestring" narrowing',
            'Stunted plant growth and uneven ripening with internal brown fruit necrosis'
        ],
        'organic_treatment': [
            'No cure exists for viral infection; remove and burn infected plants immediately',
            'Dip hands and tools in skim milk or 20% non-fat dry milk solution before pruning (milk proteins deactivate tobamoviruses)'
        ],
        'chemical_treatment': [
            'Chemical sprays are ineffective against plant viruses',
            'Sterilize pruning shears and greenhouse benches with 10% trisodium phosphate (TSP)'
        ],
        'prevention': [
            'Plant TMV/ToMV resistant varieties (designated by "T" or "TMV" on seed packets)',
            'Smokers must wash hands thoroughly with soap before touching plants (tobacco carries virus)',
            'Disinfect all stakes, trellis wires, and seedling trays before reuse'
        ]
    },
    'Tomato___healthy': {
        'crop': 'Tomato',
        'condition': 'Healthy Tomato Foliage',
        'is_healthy': True,
        'pathogen': 'None',
        'severity': 'None',
        'summary': 'Vibrant, compound green tomato foliage with glandular hairs, strong stems, and vigorous flower cluster production.',
        'symptoms': ['Pristine compound leaves', 'Rich deep green color', 'Healthy flower trusses'],
        'organic_treatment': ['Regular compost tea and balanced organic fertilizer.'],
        'chemical_treatment': ['None required.'],
        'prevention': ['Maintain consistent soil moisture, mulch well, and prune suckers for optimal airflow.']
    }
}


def get_crop_list():
    """Return unique list of crops in dataset."""
    crops = set()
    for item in DISEASE_INFO.values():
        crops.add(item['crop'])
    return sorted(list(crops))


def get_diseases_by_crop(crop_name):
    """Return all diseases for a specific crop."""
    matches = {}
    for class_id, info in DISEASE_INFO.items():
        if info['crop'].lower() == crop_name.lower():
            matches[class_id] = info
    return matches
