"""Round 2 of the 3x push (A2Z Prep, original). Hand-written facts checked against standard sources; numbers computed.
Run: python3 tools/pool/new/r2_x3.py > tools/pool/new/r2_x3.json"""
import json, random, re, math
from fractions import Fraction as F
random.seed(2122)
Q = []
seen = set()


def n(x):
    if isinstance(x, float): return f'{x:.2f}'.rstrip('0').rstrip('.')
    x = F(x); return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def add(s, t, q, a, w, m, ex, lv='M'):
    if q in seen: return
    seen.add(q)
    o = [str(a)]
    for x in map(str, w):
        k = 1
        while x in o:
            mt = re.search(r'\d+', x); assert mt, (q, x)
            x = x[:mt.start()] + str(int(mt.group(0)) + k) + x[mt.end():]; k += 1
        o.append(x)
    assert len(set(o)) == 4, (q, o)
    random.shuffle(o)
    Q.append(dict(subject=s, topic=t, q=q, o=o, a=o.index(str(a)), m=m, level=lv, exams=ex))


TA = [
 ('"கடல்" என்பதன் ஒத்த பொருள் சொல்:', 'ஆழி', ['ஆறு', 'குளம்', 'ஏரி'], 'ஆழி, பரவை, முந்நீர் ஆகியவை கடலைக் குறிக்கும்.'),
 ('"மலை" என்பதன் ஒத்த பொருள் சொல்:', 'வரை', ['வயல்', 'கானல்', 'ஓடை'], 'வரை, குன்று, சிலம்பு மலையைக் குறிக்கும்.'),
 ('"பூ" என்பதன் ஒத்த பொருள் சொல்:', 'மலர்', ['இலை', 'காய்', 'வேர்'], 'மலர், அலர், போது பூவைக் குறிக்கும்.'),
 ('"வானம்" என்பதன் ஒத்த பொருள் சொல்:', 'விசும்பு', ['புவி', 'புனல்', 'கனல்'], 'விசும்பு, வான், விண் வானத்தைக் குறிக்கும்.'),
 ('"நெருப்பு" என்பதன் ஒத்த பொருள் சொல்:', 'தீ', ['நீர்', 'வளி', 'மண்'], 'தீ, கனல், எரி நெருப்பைக் குறிக்கும்.'),
 ('"அன்பு" என்பதன் எதிர்ச்சொல்:', 'வெறுப்பு', ['பாசம்', 'நேசம்', 'காதல்'], 'அன்பு × வெறுப்பு.'),
 ('"புகழ்" என்பதன் எதிர்ச்சொல்:', 'இகழ்', ['பெருமை', 'சிறப்பு', 'மதிப்பு'], 'புகழ் × இகழ்.'),
 ('"நன்மை" என்பதன் எதிர்ச்சொல்:', 'தீமை', ['நலம்', 'இனிமை', 'பெருமை'], 'நன்மை × தீமை.'),
 ('"பகல்" என்பதன் எதிர்ச்சொல்:', 'இரவு', ['காலை', 'மாலை', 'நண்பகல்'], 'பகல் × இரவு.'),
 ('"அறிவு" என்பதன் எதிர்ச்சொல்:', 'அறியாமை', ['ஞானம்', 'கல்வி', 'புலமை'], 'அறிவு × அறியாமை.'),
 ('"செல்வம்" என்பதன் எதிர்ச்சொல்:', 'வறுமை', ['பொருள்', 'வளம்', 'திரு'], 'செல்வம் × வறுமை.'),
 ('"தொடக்கம்" என்பதன் எதிர்ச்சொல்:', 'முடிவு', ['ஆரம்பம்', 'துவக்கம்', 'தோற்றம்'], 'தொடக்கம் × முடிவு.'),
 ('"பெரியது" என்பதன் எதிர்ச்சொல்:', 'சிறியது', ['பெருமை', 'உயர்ந்தது', 'நீண்டது'], 'பெரியது × சிறியது.'),
 ('"தாமரை" என்ற சொல்லின் வேறு பெயர்:', 'கமலம்', ['அல்லி', 'குவளை', 'முல்லை'], 'தாமரைக்கு கமலம், முளரி, பங்கயம் என்ற பெயர்களும் உண்டு.'),
 ('"யானை" என்பதன் வேறு பெயர்:', 'களிறு', ['பரி', 'மான்', 'புலி'], 'களிறு, வேழம், கரி யானையைக் குறிக்கும்; பரி குதிரை.'),
 ('"குதிரை" என்பதன் வேறு பெயர்:', 'பரி', ['களிறு', 'ஆன்', 'எருது'], 'பரி, புரவி குதிரையைக் குறிக்கும்.'),
 ('"பசு" என்பதன் வேறு பெயர்:', 'ஆன்', ['பரி', 'களிறு', 'மான்'], 'ஆ, ஆன் பசுவைக் குறிக்கும்.'),
 ('"சோழ நாடு சோறுடைத்து" என்று கூறப்படுவது ஏன்?', 'நெல் விளைச்சல் மிகுதியால்', ['மலைகள் மிகுதியால்', 'கடல் வணிகத்தால்', 'தங்கச் சுரங்கத்தால்'], 'காவிரி வளத்தால் சோழநாடு நெல் மிகுந்தது.'),
 ('"தமிழ்நாட்டின் நெற்களஞ்சியம்" என்று அழைக்கப்படும் மாவட்டம்:', 'தஞ்சாவூர்', ['மதுரை', 'கோயம்புத்தூர்', 'சேலம்'], 'காவிரி டெல்டாவில் உள்ள தஞ்சாவூர் நெற்களஞ்சியம் எனப்படுகிறது.'),
 ('"அகநானூறு" எத்தனை பாடல்களைக் கொண்டது?', '400', ['500', '100', '1330'], 'அகநானூறு 400 அகப்பாடல்கள் கொண்ட எட்டுத்தொகை நூல்.'),
 ('"புறநானூறு" எத்தனை பாடல்களைக் கொண்டது?', '400', ['300', '500', '133'], 'புறநானூறு 400 புறப்பாடல்கள் கொண்டது.'),
 ('அகம், புறம் என்று இலக்கியத்தைப் பிரிப்பதில் "அகம்" குறிப்பது:', 'காதல் வாழ்க்கை', ['போர் வாழ்க்கை', 'அரசியல்', 'வணிகம்'], 'அகம் காதல் (அக வாழ்வு); புறம் போர், கொடை, அறம் போன்றவை.'),
 ('ஐந்திணைகளுள் "குறிஞ்சி" எந்த நிலத்தைக் குறிக்கும்?', 'மலையும் மலை சார்ந்த இடமும்', ['கடலும் கடல் சார்ந்த இடமும்', 'வயலும் வயல் சார்ந்த இடமும்', 'காடும் காடு சார்ந்த இடமும்'], 'குறிஞ்சி மலை; முல்லை காடு; மருதம் வயல்; நெய்தல் கடல்; பாலை வறண்ட நிலம்.'),
 ('ஐந்திணைகளுள் "நெய்தல்" எந்த நிலத்தைக் குறிக்கும்?', 'கடலும் கடல் சார்ந்த இடமும்', ['மலையும் மலை சார்ந்த இடமும்', 'காடும் காடு சார்ந்த இடமும்', 'வயலும் வயல் சார்ந்த இடமும்'], 'நெய்தல் கடற்கரை நிலம்.'),
 ('ஐந்திணைகளுள் "மருதம்" எந்த நிலத்தைக் குறிக்கும்?', 'வயலும் வயல் சார்ந்த இடமும்', ['மலையும் மலை சார்ந்த இடமும்', 'கடலும் கடல் சார்ந்த இடமும்', 'மணலும் மணல் சார்ந்த இடமும்'], 'மருதம் வயல் நிலம்.'),
 ('ஐந்திணைகளுள் "முல்லை" எந்த நிலத்தைக் குறிக்கும்?', 'காடும் காடு சார்ந்த இடமும்', ['வயலும் வயல் சார்ந்த இடமும்', 'கடலும் கடல் சார்ந்த இடமும்', 'மலையும் மலை சார்ந்த இடமும்'], 'முல்லை காட்டு நிலம்.'),
 ('"திருக்குறள்" முதன் முதலில் அச்சிடப்பட்ட ஆண்டு:', '1812', ['1709', '1900', '1856'], 'திருக்குறள் 1812-இல் தஞ்சை ஞானப்பிரகாசரால் முதலில் அச்சிடப்பட்டது.'),
 ('திருக்குறளை ஆங்கிலத்தில் மொழிபெயர்த்த பாதிரியார்களுள் ஒருவர்:', 'ஜி. யு. போப்', ['கால்டுவெல்', 'சீகன் பால்கு', 'வீரமாமுனிவர்'], 'ஜி. யு. போப் திருக்குறள், திருவாசகம், நாலடியார் ஆகியவற்றை ஆங்கிலத்தில் மொழிபெயர்த்தார்.'),
 ('"கம்பன் வீட்டுக் கட்டுத்தறியும் கவி பாடும்" இதில் போற்றப்படுபவர்:', 'கம்பர்', ['ஒளவையார்', 'திருவள்ளுவர்', 'பாரதியார்'], 'கம்பரின் புலமையைப் போற்றும் பழமொழி.'),
 ('"யாதும் ஊரே யாவரும் கேளிர்" என்று பாடியவர்:', 'கணியன் பூங்குன்றனார்', ['ஒளவையார்', 'கபிலர்', 'பரணர்'], 'புறநானூற்றில் கணியன் பூங்குன்றனார் பாடியது.'),
 ('"தேமதுரத் தமிழோசை உலகமெலாம் பரவும்வகை செய்தல் வேண்டும்" என்று பாடியவர்:', 'பாரதியார்', ['பாரதிதாசன்', 'நாமக்கல் கவிஞர்', 'கவிமணி'], 'இது பாரதியாரின் வரிகள்.'),
 ('"எங்கள் வாழ்வும் எங்கள் வளமும் மங்காத தமிழ் என்று சங்கே முழங்கு" என்று பாடியவர்:', 'பாரதிதாசன்', ['பாரதியார்', 'கண்ணதாசன்', 'சுரதா'], 'இது பாரதிதாசனின் புகழ்பெற்ற வரிகள்.'),
 ('"குயில் பாட்டு" இயற்றியவர்:', 'பாரதியார்', ['பாரதிதாசன்', 'கவிமணி', 'வாணிதாசன்'], 'குயில் பாட்டு, கண்ணன் பாட்டு, பாஞ்சாலி சபதம் பாரதியாரின் படைப்புகள்.'),
 ('"பாஞ்சாலி சபதம்" இயற்றியவர்:', 'பாரதியார்', ['பாரதிதாசன்', 'கம்பர்', 'வில்லிபுத்தூரார்'], 'பாஞ்சாலி சபதம் பாரதியாரின் காவியம்.'),
 ('"அழகின் சிரிப்பு" நூலின் ஆசிரியர்:', 'பாரதிதாசன்', ['பாரதியார்', 'நாமக்கல் கவிஞர்', 'கண்ணதாசன்'], 'அழகின் சிரிப்பு பாரதிதாசனின் படைப்பு.'),
 ('"மலைக்கள்ளன்" நாவலின் ஆசிரியர்:', 'நாமக்கல் கவிஞர் வெ. இராமலிங்கம் பிள்ளை', ['கல்கி', 'அகிலன்', 'மு. வரதராசனார்'], 'மலைக்கள்ளன் நாமக்கல் கவிஞர் எழுதிய நாவல்.'),
 ('"பொன்னியின் செல்வன்" நாவலின் ஆசிரியர்:', 'கல்கி', ['அகிலன்', 'சாண்டில்யன்', 'ஜெயகாந்தன்'], 'கல்கி கிருஷ்ணமூர்த்தி பொன்னியின் செல்வனை எழுதினார்.'),
 ('ஞானபீட விருது பெற்ற முதல் தமிழ் எழுத்தாளர்:', 'அகிலன்', ['ஜெயகாந்தன்', 'கல்கி', 'மு. வரதராசனார்'], 'அகிலன் "சித்திரப்பாவை" நாவலுக்காக 1975-இல் ஞானபீட விருது பெற்றார்.'),
 ('"சித்திரப்பாவை" நாவலின் ஆசிரியர்:', 'அகிலன்', ['கல்கி', 'ஜெயகாந்தன்', 'சுஜாதா'], 'சித்திரப்பாவை அகிலனின் நாவல்.'),
 ('"திருவிளையாடற் புராணம்" இயற்றியவர்:', 'பரஞ்சோதி முனிவர்', ['சேக்கிழார்', 'கச்சியப்ப சிவாச்சாரியார்', 'குமரகுருபரர்'], 'திருவிளையாடற் புராணம் பரஞ்சோதி முனிவர் இயற்றியது.'),
 ('"கந்தபுராணம்" இயற்றியவர்:', 'கச்சியப்ப சிவாச்சாரியார்', ['பரஞ்சோதி முனிவர்', 'சேக்கிழார்', 'அருணகிரிநாதர்'], 'கந்தபுராணம் கச்சியப்ப சிவாச்சாரியார் இயற்றியது.'),
 ('"திருப்புகழ்" இயற்றியவர்:', 'அருணகிரிநாதர்', ['மாணிக்கவாசகர்', 'தாயுமானவர்', 'பட்டினத்தார்'], 'முருகன் மீது பாடப்பட்ட திருப்புகழ் அருணகிரிநாதரின் படைப்பு.'),
 ('தேவாரம் பாடிய மூவருள் இல்லாதவர்:', 'மாணிக்கவாசகர்', ['திருஞானசம்பந்தர்', 'திருநாவுக்கரசர்', 'சுந்தரர்'], 'தேவார மூவர்: சம்பந்தர், அப்பர், சுந்தரர்; மாணிக்கவாசகர் திருவாசகம் பாடினார்.'),
 ('ஆழ்வார்களின் பாடல்களின் தொகுப்பு:', 'நாலாயிர திவ்யப் பிரபந்தம்', ['தேவாரம்', 'திருமுறை', 'திருப்புகழ்'], 'பன்னிரு ஆழ்வார்களின் பாடல்கள் நாலாயிர திவ்யப் பிரபந்தம்.'),
 ('"ஆண்டாள்" இயற்றிய நூல்களுள் ஒன்று:', 'திருப்பாவை', ['திருவெம்பாவை', 'திருவாசகம்', 'தேவாரம்'], 'திருப்பாவை, நாச்சியார் திருமொழி ஆண்டாளின் படைப்புகள்; திருவெம்பாவை மாணிக்கவாசகர்.'),
 ('"புத்தகம்" என்ற சொல் எந்த மொழியிலிருந்து வந்தது?', 'வடமொழி', ['ஆங்கிலம்', 'அரபு', 'போர்த்துகீசியம்'], 'புத்தகம் (புஸ்தகம்) வடமொழிச் சொல்; தூய தமிழில் நூல், பொத்தகம்.'),
 ('"பள்ளிக்கூடம்" என்பதில் உள்ள புணர்ச்சி:', 'வல்லினம் மிகுதல்', ['மெய் கெடுதல்', 'உயிர் கெடுதல்', 'திரிதல் இல்லை'], 'பள்ளி + கூடம் = பள்ளிக்கூடம்; "க்" மிகுந்தது.'),
 ('"மரம் + வேர்" சேர்ந்து எவ்வாறு வரும்?', 'மரவேர்', ['மரம்வேர்', 'மரத்துவேர்', 'மரவ்வேர்'], 'நிலைமொழி இறுதி "ம்" கெட்டு மரவேர் ஆகிறது.'),
 ('"கண் + ஒளி" சேர்ந்து எவ்வாறு வரும்?', 'கண்ணொளி', ['கணொளி', 'கண்ஒளி', 'கண்ணோளி'], 'தனிக்குறில் முன் ஒற்று உயிர் வர இரட்டிக்கும்: கண்ணொளி.'),
 ('"அவள் பாடினாள்" வாக்கியத்தில் "அவள்" எந்தப் பால்?', 'பெண்பால்', ['ஆண்பால்', 'பலர்பால்', 'ஒன்றன்பால்'], 'அவள் பெண்பால்; அவன் ஆண்பால்; அவர்கள் பலர்பால்.'),
 ('"மாடு மேய்ந்தது" என்பதில் "மாடு" எந்தப் பால்?', 'ஒன்றன்பால்', ['பலவின்பால்', 'ஆண்பால்', 'பலர்பால்'], 'அஃறிணையில் ஒன்றைக் குறிப்பது ஒன்றன்பால்.'),
 ('உயர்திணை என்பது:', 'மக்களைக் குறிப்பது', ['விலங்குகளைக் குறிப்பது', 'பொருட்களைக் குறிப்பது', 'இடங்களைக் குறிப்பது'], 'மக்கள், தேவர், நரகர் உயர்திணை; மற்றவை அஃறிணை.'),
 ('"ஓடினான்" என்ற சொல்லில் "ஆன்" என்பது:', 'ஆண்பால் வினைமுற்று விகுதி', ['பெண்பால் விகுதி', 'கால இடைநிலை', 'பகுதி'], 'ஓடு (பகுதி) + இன் (இறந்தகால இடைநிலை) + ஆன் (ஆண்பால் விகுதி).'),
 ('"படித்தான்" என்ற சொல்லின் பகுதி:', 'படி', ['படித்', 'த்', 'ஆன்'], 'படி + த் + த் + ஆன்; பகுதி "படி".'),
 ('இலக்கண முறைப்படி "எழுத்து, சொல், பொருள், யாப்பு, அணி" என்பவை:', 'ஐந்திலக்கணம்', ['ஐம்பெருங்காப்பியம்', 'ஐந்திணை', 'ஐம்பூதங்கள்'], 'தமிழ் இலக்கணம் ஐந்து வகை.'),
 ('வெண்பாவின் ஈற்றடி எத்தனை சீர்களைக் கொண்டது?', '3', ['4', '2', '5'], 'வெண்பாவின் ஈற்றடி முச்சீர்; மற்ற அடிகள் நாற்சீர்.'),
 ('திருக்குறள் எந்த பா வகையைச் சேர்ந்தது?', 'குறள் வெண்பா', ['ஆசிரியப்பா', 'கலிப்பா', 'வஞ்சிப்பா'], 'திருக்குறள் இரண்டடி கொண்ட குறள் வெண்பாவால் ஆனது.'),
 ('"தேன் போன்ற மொழி" இதில் உள்ள அணி:', 'உவமை அணி', ['உருவக அணி', 'தற்குறிப்பேற்ற அணி', 'வஞ்சப் புகழ்ச்சி அணி'], 'போன்ற என்ற உவம உருபு வருவதால் உவமை அணி.'),
 ('"முகத்தாமரை" இதில் உள்ள அணி:', 'உருவக அணி', ['உவமை அணி', 'பின்வருநிலை அணி', 'இல்பொருள் உவமை அணி'], 'முகமே தாமரை என உவமேயத்தையும் உவமானத்தையும் ஒன்றாக்குவது உருவகம்.'),
 ('"தமிழ் மொழியின் சிறப்பு எழுத்து" எனப்படுவது:', 'ழ', ['ள', 'ல', 'ற'], '"ழ" தமிழுக்கே உரிய சிறப்பு எழுத்து எனப் போற்றப்படுகிறது.'),
 ('தமிழ் செம்மொழியாக அறிவிக்கப்பட்ட ஆண்டு:', '2004', ['2008', '1956', '2010'], 'இந்திய அரசு 2004-இல் தமிழை முதல் செம்மொழியாக அறிவித்தது.'),
 ('உலகத் தமிழ் மாநாடு முதன் முதலில் நடைபெற்ற நகரம்:', 'கோலாலம்பூர்', ['சென்னை', 'மதுரை', 'கொழும்பு'], 'முதல் உலகத் தமிழ் மாநாடு 1966-இல் கோலாலம்பூரில் நடைபெற்றது.'),
]
for q, a, w, m in TA: add('Tamil', 'Tamil language and literature', q, a, w, m, ['TNG4'])

TN = [
 ('Which Pandya king is credited with defeating the Cholas and Cheras at the Battle of Talaiyalanganam?', 'Nedunjeliyan', ['Karikala', 'Senguttuvan', 'Rajaraja'], 'Talaiyalanganam victory is praised in Sangam poems (Maduraikanchi) about Nedunjeliyan.'),
 ('The Grand Anicut (Kallanai) across the Kaveri is attributed to:', 'Karikala Chola', ['Rajaraja Chola I', 'Rajendra Chola I', 'Kulottunga I'], 'The Kallanai is traditionally attributed to the early Chola king Karikala.'),
 ('Who founded the Madras Mahajana Sabha (1884)?', 'M. Viraraghavachariar and others', ['Periyar', 'Rajaji', 'Kamaraj'], 'It was founded in 1884 by Viraraghavachariar, G. Subramania Iyer, P. Ananda Charlu and others.'),
 ('The newspaper "The Hindu" was started in 1878 in:', 'Madras', ['Madurai', 'Coimbatore', 'Tiruchirappalli'], 'The Hindu began in Madras in 1878.'),
 ('The Justice Party was formed in 1916 mainly to represent:', 'non-Brahmin interests', ['textile workers', 'farmers of the delta', 'the princely states'], 'The South Indian Liberal Federation (Justice Party) worked for non-Brahmin representation.'),
 ('Who was known as "Kappalottiya Tamizhan"?', 'V. O. Chidambaram Pillai', ['Subramania Bharati', 'Subramaniya Siva', 'Vanchinathan'], 'VOC, "the Tamil who sailed the ship", ran swadeshi steamers.'),
 ('Velu Nachiyar, who fought the British in the 18th century, was the queen of:', 'Sivaganga', ['Ramanathapuram', 'Pudukkottai', 'Madurai'], 'Velu Nachiyar recovered Sivaganga in 1780.'),
 ('Puli Thevar resisted the British and the Nawab from which region?', 'Nerkattumseval (Tirunelveli)', ['Thanjavur', 'Vellore', 'Salem'], 'Puli Thevar of Nerkattumseval was an early poligar resister.'),
 ('The Vellore Mutiny took place in:', '1806', ['1857', '1799', '1835'], 'Sepoys at Vellore revolted on 10 July 1806.'),
 ('Veerapandiya Kattabomman was the poligar of:', 'Panchalankurichi', ['Sivaganga', 'Ettayapuram', 'Madurai'], 'Kattabomman of Panchalankurichi was hanged in 1799.'),
 ('Which river is called the lifeline of Madurai?', 'Vaigai', ['Kaveri', 'Thamirabarani', 'Palar'], 'Madurai stands on the Vaigai.'),
 ('The Thamirabarani river flows mainly through which districts?', 'Tirunelveli and Thoothukudi', ['Salem and Erode', 'Vellore and Chennai', 'Thanjavur and Nagapattinam'], 'It rises in the Western Ghats and reaches the Gulf of Mannar.'),
 ('Pamban Bridge connects the mainland to:', 'Rameswaram island', ['Sriharikota', 'Kanyakumari', 'Mamallapuram'], 'The Pamban sea bridge links Rameswaram with the mainland.'),
 ('Hogenakkal Falls is on the river:', 'Kaveri', ['Vaigai', 'Bhavani', 'Thamirabarani'], 'Hogenakkal, in Dharmapuri district, is on the Kaveri.'),
 ('Gulf of Mannar Marine National Park lies between Tamil Nadu and:', 'Sri Lanka', ['Maldives', 'Andaman Islands', 'Lakshadweep'], 'The Gulf of Mannar separates India and Sri Lanka.'),
 ('Neyveli in Tamil Nadu is famous for:', 'lignite mining', ['tea', 'iron ore', 'silk'], 'NLC India mines lignite at Neyveli.'),
 ('Which Tamil Nadu district is known for the Salem steel plant and magnesite?', 'Salem', ['Erode', 'Namakkal', 'Karur'], 'Salem has a SAIL steel plant and magnesite deposits.'),
 ('Sivakasi is famous for:', 'fireworks and printing', ['silk sarees', 'brassware', 'coffee'], 'Sivakasi is India\'s fireworks and printing hub.'),
 ('The Tamil Nadu government\'s free breakfast scheme for primary school children is called:', 'Chief Minister\'s Breakfast Scheme', ['Amma Unavagam', 'Pudhumai Penn', 'Naan Mudhalvan'], 'The CM Breakfast Scheme started in 2022 for government primary schools.'),
 ('"Pudhumai Penn" scheme of Tamil Nadu gives monthly support to:', 'girl students from government schools pursuing higher education', ['farmers', 'senior citizens', 'fishermen'], 'Eligible girls get ₹1,000 a month for higher studies.'),
]
for q, a, w, m in TN: add('General Awareness', 'Tamil Nadu GK', q, a, w, m, ['TNG4'])

RJ = [
 ('The Hawa Mahal in Jaipur was built by:', 'Maharaja Sawai Pratap Singh', ['Sawai Jai Singh II', 'Man Singh I', 'Ram Singh II'], 'Hawa Mahal was built in 1799 by Sawai Pratap Singh.'),
 ('The Amber (Amer) Fort was begun by:', 'Raja Man Singh I', ['Sawai Jai Singh II', 'Rao Jodha', 'Rana Kumbha'], 'Man Singh I started Amer Fort in the late 16th century.'),
 ('The Kumbhalgarh Fort, with one of the longest walls in the world, was built by:', 'Rana Kumbha', ['Rana Sanga', 'Maharana Pratap', 'Rana Hammir'], 'Rana Kumbha built Kumbhalgarh in the 15th century.'),
 ('Mehrangarh Fort is in:', 'Jodhpur', ['Bikaner', 'Jaisalmer', 'Udaipur'], 'Mehrangarh overlooks Jodhpur.'),
 ('Junagarh Fort is in:', 'Bikaner', ['Jodhpur', 'Jaipur', 'Kota'], 'Junagarh Fort is in Bikaner.'),
 ('The Hill Forts of Rajasthan, a UNESCO site, include all of these EXCEPT:', 'Mehrangarh', ['Chittorgarh', 'Kumbhalgarh', 'Ranthambore'], 'The six hill forts are Chittorgarh, Kumbhalgarh, Ranthambore, Gagron, Amber and Jaisalmer.'),
 ('Gagron Fort, a water fort, is in which district?', 'Jhalawar', ['Kota', 'Bundi', 'Baran'], 'Gagron is in Jhalawar district.'),
 ('Ranakpur is famous for:', 'a Jain temple with 1,444 carved pillars', ['a tiger reserve', 'salt lake', 'a desert festival'], 'The Ranakpur Jain temple (Pali district) is known for its pillars.'),
 ('The Rana Pratap Sagar dam is on the river:', 'Chambal', ['Mahi', 'Banas', 'Luni'], 'Rana Pratap Sagar (Rawatbhata) is on the Chambal.'),
 ('Bisalpur dam, a major source of drinking water for Jaipur and Ajmer, is on the river:', 'Banas', ['Chambal', 'Luni', 'Mahi'], 'Bisalpur dam is on the Banas in Tonk district.'),
 ('Sariska Tiger Reserve is in which district?', 'Alwar', ['Sawai Madhopur', 'Bharatpur', 'Bundi'], 'Sariska is in Alwar district.'),
 ('Mukundra Hills Tiger Reserve is near:', 'Kota', ['Udaipur', 'Jaisalmer', 'Sikar'], 'Mukundra Hills lies in Kota and nearby districts.'),
 ('Rajasthan\'s state tree is the:', 'khejri', ['neem', 'banyan', 'peepal'], 'The khejri (Prosopis cineraria) is the state tree.'),
 ('Rajasthan\'s state flower is the:', 'rohida', ['lotus', 'marigold', 'jasmine'], 'Rohida (Tecomella undulata) is the state flower.'),
 ('The Bishnoi community, known for protecting khejri trees and blackbuck, is linked with the sacrifice of Amrita Devi at:', 'Khejarli', ['Pushkar', 'Nathdwara', 'Deshnok'], 'In 1730 Amrita Devi and others died at Khejarli protecting trees.'),
 ('The Karni Mata temple, famous for rats, is at:', 'Deshnok (Bikaner)', ['Nathdwara', 'Pushkar', 'Mount Abu'], 'Karni Mata temple is at Deshnok near Bikaner.'),
 ('Phad painting is a scroll painting tradition of:', 'Rajasthan', ['Odisha', 'Bihar', 'West Bengal'], 'Phad paintings of Bhilwara narrate folk epics like Pabuji.'),
 ('Kathputli is the traditional ___ of Rajasthan.', 'string puppetry', ['shadow puppetry', 'mask dance', 'drum dance'], 'Kathputli is string puppetry.'),
 ('Kalbelia is a dance of Rajasthan associated with which community?', 'snake charmers', ['fishermen', 'weavers', 'potters'], 'Kalbelia, a UNESCO-listed dance, belongs to the snake-charmer community.'),
 ('Pokhran, site of India\'s nuclear tests, is in which district?', 'Jaisalmer', ['Barmer', 'Bikaner', 'Jodhpur'], 'Pokhran is in Jaisalmer district.'),
 ('The Mangarh hill massacre (1913) of Bhil tribals led by Govind Guru took place on the border of Rajasthan and:', 'Gujarat', ['Madhya Pradesh', 'Haryana', 'Punjab'], 'Mangarh is in Banswara district on the Rajasthan–Gujarat border.'),
 ('Barmer in Rajasthan is important for:', 'crude oil production', ['tea', 'copper', 'gold'], 'The Mangala and other oilfields are in Barmer.'),
]
for q, a, w, m in RJ: add('General Awareness', 'Rajasthan GK', q, a, w, m, ['RJCET'])

AP = [
 ('Gautamiputra Satakarni\'s achievements are recorded in the Nasik inscription of his:', 'mother Gautami Balashri', ['son Vasishthiputra Pulumavi', 'minister', 'queen'], 'The Nasik prashasti was issued by his mother.'),
 ('The Amaravati stupa flourished mainly under the:', 'Satavahanas', ['Kakatiyas', 'Vijayanagara rulers', 'Qutb Shahis'], 'The great stupa grew under Satavahana patronage.'),
 ('Acharya Nagarjuna, linked with Nagarjunakonda, founded which school of Buddhist philosophy?', 'Madhyamaka', ['Yogachara', 'Theravada', 'Vajrayana'], 'Nagarjuna founded the Madhyamaka (middle way) school.'),
 ('The Eastern Chalukyas of Vengi were founded by:', 'Kubja Vishnuvardhana', ['Pulakeshin II', 'Rajaraja Narendra', 'Vijayaditya'], 'Pulakeshin II\'s brother Kubja Vishnuvardhana founded the line around 624 CE.'),
 ('Nannaya began the Telugu Mahabharata under the patronage of:', 'Rajaraja Narendra', ['Krishnadevaraya', 'Ganapati Deva', 'Prataparudra'], 'Nannaya was court poet of Rajaraja Narendra of Vengi.'),
 ('Rudrama Devi belonged to which dynasty?', 'Kakatiya', ['Satavahana', 'Reddi', 'Eastern Chalukya'], 'Rudrama Devi ruled the Kakatiya kingdom in the 13th century.'),
 ('The Battle of Talikota (1565) led to the decline of:', 'the Vijayanagara Empire', ['the Kakatiya kingdom', 'the Qutb Shahi kingdom', 'the Mughal Empire'], 'An alliance of Deccan sultanates defeated Vijayanagara.'),
 ('Allasani Peddana, one of the Ashtadiggajas, wrote:', 'Manucharitra', ['Amuktamalyada', 'Kanyasulkam', 'Andhra Mahabharatam'], 'Peddana wrote Manucharitra; Krishnadevaraya wrote Amuktamalyada.'),
 ('Who wrote the Telugu social play "Kanyasulkam"?', 'Gurajada Apparao', ['Kandukuri Veeresalingam', 'Viswanatha Satyanarayana', 'Sri Sri'], 'Kanyasulkam (1892) attacks the bride-price custom.'),
 ('Kandukuri Veeresalingam is best known for promoting:', 'widow remarriage and women\'s education', ['the Telangana movement', 'the Rampa rebellion', 'the Swadeshi steamer company'], 'He is called the father of the Telugu renaissance.'),
 ('Andhra State was formed in 1953 with its capital at:', 'Kurnool', ['Hyderabad', 'Vijayawada', 'Visakhapatnam'], 'Kurnool was the capital of Andhra State from 1953 to 1956.'),
 ('Who was the first Chief Minister of Andhra State (1953)?', 'Tanguturi Prakasam', ['Neelam Sanjiva Reddy', 'Bezawada Gopala Reddy', 'Kasu Brahmananda Reddy'], 'Tanguturi Prakasam, "Andhra Kesari", was the first CM.'),
 ('Who was the first Chief Minister of Andhra Pradesh (1956)?', 'Neelam Sanjiva Reddy', ['Tanguturi Prakasam', 'N. T. Rama Rao', 'Damodaram Sanjivayya'], 'Neelam Sanjiva Reddy later became President of India.'),
 ('The Srisailam dam is built on the river:', 'Krishna', ['Godavari', 'Penna', 'Tungabhadra'], 'Srisailam dam is on the Krishna.'),
 ('The Prakasam Barrage is at:', 'Vijayawada', ['Rajahmundry', 'Nellore', 'Kurnool'], 'Prakasam Barrage spans the Krishna at Vijayawada.'),
 ('The Coringa Wildlife Sanctuary is known for:', 'mangrove forests', ['lions', 'desert wildlife', 'snow leopards'], 'Coringa near Kakinada protects mangroves.'),
 ('Red sanders (red sandalwood) is found mainly in which hills of Andhra Pradesh?', 'Seshachalam', ['Nallamala only', 'Araku', 'Horsley Hills'], 'Seshachalam hills (biosphere reserve) are home to red sanders.'),
 ('Which is the largest tiger reserve in India by area?', 'Nagarjunasagar–Srisailam', ['Ranthambore', 'Sundarbans', 'Corbett'], 'NSTR spreads over Andhra Pradesh and Telangana.'),
 ('Mangampeta in Andhra Pradesh is known for deposits of:', 'barytes', ['coal', 'gold', 'mica'], 'Mangampeta has one of the largest barytes deposits.'),
 ('Etikoppaka in Andhra Pradesh is famous for:', 'lacquered wooden toys', ['silk sarees', 'brassware', 'carpets'], 'Etikoppaka toys carry a GI tag.'),
 ('Burra Katha is a form of:', 'storytelling with music', ['shadow puppetry', 'martial art', 'temple architecture'], 'Burra Katha is narrative performance with drums.'),
 ('Annamacharya composed kirtanas in praise of:', 'Lord Venkateswara', ['Lord Shiva', 'Lord Rama', 'Goddess Kanaka Durga'], 'Annamacharya of Tallapaka composed thousands of songs on Venkateswara.'),
]
for q, a, w, m in AP: add('General Awareness', 'Andhra Pradesh GK', q, a, w, m, ['APG1'])

DM = [
 ('A restaurant owner finds that a popular dish uses an ingredient whose supplier has started adulterating it. Switching suppliers raises costs by 8%. What should the owner do?', 'Switch to a reliable supplier and adjust the price or menu if needed', ['Keep the cheap supplier quietly', 'Remove the dish without explaining', 'Ask staff to hide the problem'], 'Food safety and honesty outweigh a moderate cost rise.'),
 ('A college can admit one more student: a candidate with slightly higher marks, or a first-generation learner with marks just below the cut-off. The college has a published policy that only marks count. What should it do?', 'Follow the published policy this year and review the policy openly for the future', ['Admit the first-generation learner secretly', 'Admit both by breaking the seat limit', 'Cancel the seat'], 'Applying published rules consistently is fair; change rules openly, not case by case.'),
 ('A manager is offered a promotion that needs relocation; her ageing parents depend on her. The company offers a remote option at lower pay. Which choice best balances both?', 'Discuss a flexible arrangement and choose based on family needs and career goals, not just pay', ['Accept relocation without discussing', 'Resign immediately', 'Refuse all change and complain'], 'Negotiating options before deciding balances duties.'),
 ('A government officer finds a contractor\'s bridge design meets rules but a cheaper, equally safe design exists. The tender is already awarded. What should the officer do?', 'Record the finding and refer it to the competent authority for a decision under the rules', ['Cancel the tender on his own', 'Ignore it completely', 'Leak it to the press'], 'Proper channels allow value-for-money review without arbitrary action.'),
 ('An employee is found working part-time for a competitor in the evenings, against company policy. The best first step is to:', 'Talk to the employee, explain the policy and the conflict, and follow the disciplinary process', ['Dismiss without hearing', 'Ignore it', 'Spread the news among staff'], 'Fair process with a hearing.'),
 ('A start-up\'s co-founders disagree on whether to accept a large investment that would dilute their control. The most sensible approach is to:', 'Evaluate the terms against the long-term plan and agree decision rules before deciding', ['Accept immediately because money is scarce', 'Reject all investment forever', 'Let the investor decide'], 'Structured evaluation protects both growth and control.'),
 ('A teacher notices a bright student\'s grades falling suddenly. The best response is to:', 'Speak privately with the student and, if needed, the parents to understand the cause', ['Announce the fall in class', 'Lower the student\'s marks further as a warning', 'Ignore it'], 'Early, private support helps find the cause.'),
 ('A city has funds for either a flyover or more buses. Traffic is heavy and many people cannot afford cars. Which is the better long-term choice?', 'More buses and better public transport', ['Only the flyover', 'Neither', 'Toll roads for cars only'], 'Public transport serves more people and reduces congestion over time.'),
]
for q, a, w, m in DM: add('Reasoning', 'Decision making', q, a, w, m, ['XAT', 'CMAT'])

R = random.Random(212)
J = ['JEEM']; JI = ['JEEM', 'IAF']; JAM = ['JAM']; AIS = ['AISSEE']
for _ in range(14):
    m1, v1, m2, v2 = R.randint(1, 6), R.randint(2, 10), R.randint(1, 6), R.randint(-6, 0)
    v = F(m1 * v1 + m2 * v2, m1 + m2)
    add('Physics', 'Conservation of momentum', f'A {m1} kg ball moving at {v1} m/s collides with a {m2} kg ball moving at {v2} m/s along the same line, and they stick together. What is their common velocity?', f'{n(float(v))} m/s', [f'{n(float(F(m1 * v1, m1 + m2)))} m/s', f'{n(float(v + 1))} m/s', f'{n(float(F(v1 + v2, 2)))} m/s'], f'Momentum: ({m1}×{v1} + {m2}×{v2})/({m1 + m2}) = {n(float(v))} m/s.', JI, 'M')
for _ in range(10):
    r_ = R.choice([1, 2, 0.5]); T = R.choice([2, 4, 1, 0.5])
    v = 2 * math.pi * r_ / T; a = v * v / r_
    add('Physics', 'Circular motion', f'A body moves in a circle of radius {r_} m, completing one revolution every {T} s. What is its centripetal acceleration? (π ≈ 3.14)', f'{n(round(4 * 3.14 ** 2 * r_ / T ** 2, 2))} m/s²', [f'{n(round(2 * 3.14 * r_ / T, 2))} m/s²', f'{n(round(4 * 3.14 ** 2 * r_ / T ** 2 * 2, 2))} m/s²', f'{n(round(3.14 * r_ / T, 2))} m/s²'], f'a = 4π²r/T² = 4 × 3.14² × {r_}/{T}² ≈ {n(round(4 * 3.14 ** 2 * r_ / T ** 2, 2))} m/s².', J, 'M')
for _ in range(10):
    q1, q2, r_ = R.choice([1, 2, 3, 4]), R.choice([1, 2, 5]), R.choice([1, 2, 3])
    Fv = F(9 * q1 * q2, r_ * r_) * 1000  # q in μC, k = 9e9 → F = 9e9 q1 q2 e-12 / r² = 9e-3 q1q2/r² N
    add('Physics', 'Electrostatics', f'Two point charges of {q1} μC and {q2} μC are {r_} m apart in vacuum. What is the force between them? (k = 9 × 10⁹ N m²/C²)', f'{n(float(Fv / 1000))} × 10⁻² N' if False else f'{n(float(F(9 * q1 * q2, r_ * r_)))} × 10⁻³ N', [f'{n(float(F(9 * q1 * q2, r_)))} × 10⁻³ N' if r_ != 1 else f'{n(float(F(9 * q1 * q2, 1) + 9))} × 10⁻³ N', f'{n(float(F(9 * q1 * q2, r_ * r_) * 10))} × 10⁻³ N', f'{n(float(F(q1 * q2, r_ * r_)))} × 10⁻³ N'], f'F = kq₁q₂/r² = 9×10⁹ × {q1}×10⁻⁶ × {q2}×10⁻⁶ / {r_}² = {n(float(F(9 * q1 * q2, r_ * r_)))} × 10⁻³ N.', J, 'M')
for _ in range(10):
    lam = R.choice([400, 500, 600, 660]);
    E = 1240 / lam
    add('Physics', 'Modern physics', f'What is the energy of a photon of wavelength {lam} nm? (hc ≈ 1240 eV nm)', f'{n(round(E, 2))} eV', [f'{n(round(E * 2, 2))} eV', f'{n(round(lam / 1240, 2))} eV', f'{n(round(E + 0.5, 2))} eV'], f'E = hc/λ = 1240/{lam} ≈ {n(round(E, 2))} eV.', J, 'E')
for _ in range(10):
    mass, nmol = R.choice([(16, 'CH₄'), (32, 'O₂'), (28, 'N₂'), (44, 'CO₂')]), R.choice([2, 0.5, 3])
    g_ = mass[0] * nmol
    add('Chemistry', 'Mole concept', f'How many molecules are in {n(float(g_))} g of {mass[1]} (molar mass {mass[0]} g/mol)? (Nₐ = 6.022 × 10²³)', f'{n(round(nmol * 6.022, 3))} × 10²³', [f'{n(round(6.022, 3))} × 10²³', f'{n(round(nmol * 6.022 * 2, 3))} × 10²³', f'{n(round(nmol * 6.022 / 2, 3))} × 10²³'], f'Moles = {n(float(g_))}/{mass[0]} = {nmol}; molecules = {nmol} × 6.022 × 10²³.', J, 'E')
for _ in range(8):
    k_, t = R.choice([0.0693, 0.1386, 0.231]), None
    th = 0.693 / k_
    add('Chemistry', 'Chemical kinetics', f'A first-order reaction has rate constant {k_} min⁻¹. What is its half-life?', f'{n(round(th, 2))} min', [f'{n(round(th * 2, 2))} min', f'{n(round(1 / k_, 2))} min', f'{n(round(th / 2, 2))} min'], f't½ = 0.693/k = 0.693/{k_} = {n(round(th, 2))} min.', J, 'M')
for _ in range(10):
    a, b = R.randint(2, 9), R.randint(2, 9)
    add('Mathematics', 'Trigonometry', f'If tan θ = {a}/{b}, what is sin θ (θ acute)?', f'{a}/√{a * a + b * b}', [f'{b}/√{a * a + b * b}', f'{a}/{b}', f'{a}/{a + b}'], f'Hypotenuse = √({a}² + {b}²) = √{a * a + b * b}; sin θ = {a}/√{a * a + b * b}.', JI, 'E')
for _ in range(10):
    a, b, c = R.randint(1, 5), R.randint(1, 5), R.randint(1, 9)
    add('Mathematics', 'Limits and derivatives', f'What is the derivative of {a}x² + {b}x + {c} at x = {c % 4 + 1}?', 2 * a * (c % 4 + 1) + b, [a * (c % 4 + 1) + b, 2 * a * (c % 4 + 1), 2 * a * (c % 4 + 1) + b + c], f'f′(x) = {2 * a}x + {b}; at x = {c % 4 + 1}: {2 * a * (c % 4 + 1) + b}.', J + JAM, 'E')
for _ in range(8):
    a, r = R.randint(1, 5), R.choice([F(1, 2), F(1, 3), F(2, 3), F(1, 4)])
    S = F(a) / (1 - r)
    add('Mathematics', 'Sequences and series', f'What is the sum to infinity of the GP {a}, {n(a * r)}, {n(a * r * r)}, …?', n(S), [n(S + 1), n(F(a) / (1 + r)), n(S * 2)], f'S∞ = a/(1 − r) = {a}/(1 − {n(r)}) = {n(S)}.', J + JAM, 'E')
for _ in range(8):
    p = R.choice([F(1, 6), F(1, 4), F(1, 3)]); k = R.choice([2, 3])
    add('Mathematics', 'Probability', f'An event has probability {n(p)} in each independent trial. What is the probability that it happens in all of {k} trials?', n(p ** k), [n(p * k), n(1 - p ** k), n(p ** (k + 1))], f'Independent: ({n(p)})^{k} = {n(p ** k)}.', J, 'E')
for _ in range(10):
    a, b, c, d = R.randint(1, 5), R.randint(1, 5), R.randint(1, 5), R.randint(1, 5)
    add('Mathematics', 'Linear algebra', f'For the matrix A = [[{a}, {b}], [{c}, {d}]], what is the trace of A²?', a * a + 2 * b * c + d * d, [(a + d) ** 2, a * a + d * d, a * a + b * c + d * d], f'trace(A²) = a² + 2bc + d² = {a * a} + {2 * b * c} + {d * d} = {a * a + 2 * b * c + d * d}.', JAM, 'M')
for _ in range(6):
    n_ = R.choice([8, 10, 12, 15])
    phi = sum(1 for k in range(1, n_ + 1) if math.gcd(k, n_) == 1)
    add('Mathematics', 'Group theory', f'How many generators does the cyclic group Z_{n_} have?', phi, [n_ - 1, phi + 1, n_ // 2], f'The generators are the residues coprime to {n_}: φ({n_}) = {phi}.', JAM, 'M')
for _ in range(16):
    a_, b_ = R.randint(100, 999), R.randint(10, 99)
    q, r = divmod(a_, b_)
    add('Mathematics', 'Arithmetic (school)', f'What is the remainder when {a_} is divided by {b_}?', r, [r + 1 if r + 1 < b_ else r - 1, (r + 5) % b_, q], f'{a_} = {b_} × {q} + {r}.', AIS, 'E')
for _ in range(12):
    p = R.choice([10, 20, 25, 50]); x = R.choice([80, 120, 200, 360, 400])
    add('Mathematics', 'Percentage (school)', f'What is {p}% of {x}?', p * x // 100, [p * x // 100 + 10, x // p, p * x // 10], f'{p}/100 × {x} = {p * x // 100}.', AIS, 'E')
for _ in range(10):
    s = R.choice([4, 5, 6, 8, 9])
    add('Mathematics', 'Mensuration (school)', f'What is the volume of a cube of side {s} cm?', f'{s ** 3} cm³', [f'{6 * s * s} cm³', f'{s * s} cm³', f'{s ** 3 + s} cm³'], f'V = side³ = {s}³ = {s ** 3} cm³.', AIS, 'E')
for _ in range(10):
    a, b = R.randint(2, 9), R.randint(2, 9)
    add('Mathematics', 'Algebra (school)', f'If x = {a} and y = {b}, what is x² − y²?', a * a - b * b, [(a - b) ** 2, a * a + b * b, a - b], f'x² − y² = {a * a} − {b * b} = {a * a - b * b}.', AIS, 'E')
print(json.dumps(Q, ensure_ascii=False, indent=0))
