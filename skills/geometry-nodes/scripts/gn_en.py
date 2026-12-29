# -*- coding: utf-8 -*-
"""English names for the ready trees: input and panel names, tooltips, frame labels, modifier warnings. Used after gn.dil('en').
Hazir agaclarin Ingilizce adlari; gn.dil('en') cagrilinca kullanilir. EN: everywhere. OZEL: one Turkish word that means something else in one tree.
A new Turkish string in a tree needs a line here, or it stays Turkish."""
EN = {
 # dagit
 'Noktalar': 'Points', 'Zemin': 'Ground', 'Öncekiler': 'Previous', 'Engel': 'Obstacle', 'Yasak': 'Keep out', 'Kaynak': 'Source', 'Yol payı': 'Path margin', 'Yarıçap': 'Radius', 'Sıklık': 'Density', 'Eğim': 'Tilt',
 'Yükseklik alt': 'Min altitude', 'Yükseklik üst': 'Max altitude', 'Ölçek alt': 'Min scale', 'Ölçek üst': 'Max scale', 'Normale uy': 'Align to normal', 'Gömme': 'Sink', 'Öbek': 'Clumping', 'Tohum': 'Seed',
 'Genel': 'General', 'Yol': 'Path', 'Zemini göster': 'Show ground', 'Gerçek': 'Realize',
 'Aday noktalar': 'Candidate points', 'Kesin yasaklar': 'Hard exclusions', 'Yumuşak kurallar (0-1)': 'Soft rules (0-1)', 'Yön, ölçek, örnek': 'Rotation, scale, instance', 'Önceki katmanla çakışma': 'Overlap with previous layer', 'Yol ve yasak': 'Path and keep out', 'Çıkış': 'Output',
 'eğri; yanına bir şey konmaz': 'curve; nothing is placed next to it', 'bina, su: altı ve çevresi boş kalır': 'building, water: the space under and around it stays empty', 'açık: tek ağ (FBX). kapalı: örnek (Unity nokta listesi)': 'on: one mesh (FBX). off: instances (Unity placement list)',
 'ölçek 1 iken kapladığı yarıçap; çakışma bundan hesaplanır': 'radius it covers at scale 1; overlap is computed from this', 'bundan dik yere konmaz': 'nothing is placed on ground steeper than this', '1: öbek öbek toplanır': '1: gathers in clumps',
 # egri
 'Nesneler': 'Objects', 'Eğri': 'Curve', 'Panel': 'Panel', 'Kazık': 'Post', 'Ölçü': 'Size', 'Panel boyu': 'Panel length', 'Köşeleri koru': 'Keep corners', 'Yıpranma': 'Wear', 'Eksik panel': 'Missing panels', 'Yatma': 'Lean',
 'boşsa eğrinin yüksekliği': 'if empty, the height of the curve', 'panel modelinin +X boyu': '+X length of the panel model', 'düz çizgili (Poly) eğride her köşeye kazık': 'a post on every corner of a straight-segment (Poly) curve', 'kazık rastgele eğilir': 'posts lean at random',
 'Kazık yerleri': 'Post positions', 'Panel: iki kazık arasına makaslanır': 'Panel: sheared between two posts',
 'Boru': 'Pipe', 'Kenar': 'Sides', 'Dirsek': 'Elbow', 'Dirsek dilim': 'Elbow segments', 'Kablo': 'Cable', 'Sarkma': 'Sag', 'Sarkma dilim': 'Sag segments', 'Flanş': 'Flange', 'Flanş aralığı': 'Flange spacing', 'Flanş payı': 'Flange overhang', 'Malzeme': 'Material', 'Doku boyu': 'Texture size', 'Boru malzemesi': 'Pipe material', 'Flanş malzemesi': 'Flange material', 'Gövde ve UV': 'Body and UV',
 'dönüş yarıçapı; boru yarıçapından büyük olsun': 'bend radius; keep it larger than the pipe radius', '0 değilse eğri noktaları direk ucudur; dirsek kapanır': 'if not 0, curve points are pole tops and elbows are off', '0: yok': '0: none', '1 UV kaç metre': 'how many metres 1 UV covers',
 'Açıklık': 'Gauge', 'Parça boyu': 'Segment length', 'Travers aralığı': 'Sleeper spacing', 'Travers eni': 'Sleeper width', 'Bozukluk': 'Disorder', 'Metal': 'Metal', 'Ahşap': 'Wood', 'Raylar': 'Rails', 'Traversler': 'Sleepers', 'rayın kesit aralığı; LOD için büyüt': 'rail cross-section spacing; raise it for LODs',
 # hareket
 'En': 'Width', 'Boy': 'Height', 'En dilim': 'Width segments', 'Boy dilim': 'Height segments', 'Rüzgâr': 'Wind', 'Genlik': 'Amplitude', 'Dalga': 'Waves', 'Karışıklık': 'Turbulence', 'Döngü': 'Loop', 'Kare': 'Frames', 'Tur': 'Cycles',
 'bez boyunca dalga sayısı': 'number of waves along the cloth', 'klip 1..Kare; Kare+1 = 1': 'clip 1..Frames; Frames+1 = 1', 'döngüde kaç dalga geçer; tam sayı': 'waves passing per loop; whole number', 'Bez ağı': 'Cloth mesh', 'Döngü zamanı': 'Loop time',
 'Yayılma': 'Spread', 'Başlangıç': 'Start', 'Hız': 'Speed', 'Düzensizlik': 'Irregularity', 'Kristal': 'Crystal', 'Oran': 'Ratio', 'Kristal boyu': 'Crystal size', 'Yüzey malzemesi': 'Surface material', 'Kristal malzemesi': 'Crystal material',
 'boş nesne: başlangıç yeri': 'empty object: where it starts', 'bir noktanın dolma hızı (1/sn)': 'fill speed of one point (1/s)', 'Kristal: sayısı sabit, boyu ısı kadar': 'Crystals: fixed count, size follows the heat', 'Simülasyon: komşu ortalaması eşiği geçince dolar': 'Simulation: fills when the neighbour average passes the threshold',
 # hizala
 'Basamak': 'Steps', 'Yükseklik': 'Rise', 'Dönüş': 'Turn', 'İlerleme': 'Run', 'İç yarıçap': 'Inner radius', 'Genişlik': 'Width', 'Kalınlık': 'Thickness', 'Yan kiriş': 'Side stringer', 'Korkuluk': 'Railing', 'Korkuluk boyu': 'Railing height',
 'basamak başına; 0: düz merdiven': 'per step; 0: straight stairs', 'basamak başına ileri; düz merdivende 0.28': 'forward per step; 0.28 for straight stairs', 'Basamak matrisi: öncekilerin çarpımı': 'Step matrix: product of the previous ones', 'Basamak parçası': 'Step part', 'Tırabzan ve göbek': 'Handrail and core',
 'Çerçeve': 'Frame', 'Derinlik': 'Depth', 'En küçük yüz': 'Smallest face', 'Cıvata': 'Bolt', 'Cıvata yarıçapı': 'Bolt radius', 'Cıvata boyu': 'Bolt length', 'Kenar payı': 'Edge margin', 'Cıvata malzemesi': 'Bolt material',
 'kenardan içeri, metre': 'inset from the edge, metres', 'eksi: içeri gömülür': 'negative: sinks inward', 'm²; küçüğüne panel açılmaz': 'm²; smaller faces get no panel', 'Cıvata: yüz köşesi başına bir nokta': 'Bolts: one point per face corner',
 # iskele
 'güverte üstünün orta çizgisi; keskin köşe yerine yay kullan': 'centre line of the deck top; use an arc instead of a sharp corner', 'Tahta': 'Plank', 'yürüme yolunun eni': 'width of the walkway', 'Tahta eni': 'Plank width', 'yol boyunca; tam sayıya otursun diye biraz oynar': 'along the path; adjusted slightly to fit a whole number', 'Boşluk': 'Gap', 'iki tahta arası, yolun ortasında': 'between two planks, at the middle of the path', 'Tahta kalınlığı': 'Plank thickness',
 'tahta başına rastgele yatma': 'random tilt per plank', 'Kayma': 'Shift', 'tahta başına yana rastgele kayma': 'random sideways shift per plank', 'Direk': 'Pole', 'Direk aralığı': 'Pole spacing', 'Direk boyu': 'Pole length', 'tepeden dibe': 'top to bottom', 'Direk üstü': 'Pole above deck', 'güvertenin üstünde kalan': 'part left above the deck', 'Direk yarıçapı': 'Pole radius', 'Direk kenarı': 'Pole sides', 'direk rastgele eğilir': 'poles lean at random', 'Kirişler': 'Beams', 'altta iki boy kirişi, direk çiftlerinde enine kiriş': 'two long beams below, cross beams at pole pairs', 'Tahta malzemesi': 'Plank material', 'Direk malzemesi': 'Pole material',
 'Dönüş çok dar: iç kenarda tahtalar üst üste biner. Eğriyi yumuşat ya da genişliği azalt': 'Turn too tight: planks overlap on the inner edge. Smooth the curve or reduce the width', 'Boy kirişleri': 'Long beams', 'Direkler ve enine kiriş': 'Poles and cross beams', 'Diz, kama yap, oynat': 'Place, wedge, jitter', 'Tahta bölmeleri': 'Plank slots', 'Tahta parçası': 'Plank part',
 # kir
 'Kırma': 'Fracture', 'Parça': 'Pieces', 'Vuruş': 'Impact', 'boş nesne: çevresinde küçük parça': 'empty object: small pieces around it', 'Yoğunlaşma': 'Focus', 'Vuruş yakınına toplanan parça oranı': 'share of pieces gathered near the impact', 'Önizleme': 'Preview', 'Patlat': 'Explode', 'dışa verirken 0': 'keep 0 when exporting', 'İç malzeme': 'Inner material',
 'Her nokta için: bütün komşularla kes': 'For each point: cut against all neighbours', 'Kesici küp: üst yüzü z=0': 'Cutter cube: top face at z=0', 'Tohum noktaları: ağın içinde': 'Seed points: inside the mesh',
 # sdf
 'Biçim': 'Shape', 'Parçalar': 'Parts', 'kapalı ağlar': 'closed meshes', 'iç köşe yarıçapı; 0: sert birleşim': 'inner corner radius; 0: hard union', 'Dış köşe': 'Outer round', 'dış köşe yarıçapı; köşe tırtığını da siler': 'outer corner radius; also removes jagged corners', 'Şişir': 'Inflate', 'Pürüz': 'Roughness noise', 'Pürüz boyu': 'Noise size', 'Ağ': 'Mesh', 'Çözünürlük': 'Resolution', 'Yumuşatma': 'Smoothing',
 'Dış köşe ya da Şişir biçimi yok etti; onlarsız gösteriliyor': 'Outer round or Inflate destroyed the shape; showing it without them', 'Parçalar ve voksel': 'Parts and voxels', 'SDF: birleş, +r, -r': 'SDF: union, +r, -r',
 'Kesim': 'Cuts', 'Kenar yumuşaklığı': 'Edge softness', 'voksel tırtığını siler': 'removes voxel jaggies', 'Düzlem kesimleri': 'Plane cuts', 'Hacim ve ağ': 'Volume and mesh',
 # vfx
 'en geniş yeri': 'widest part', 'Yay': 'Arc', 'Tepe yeri': 'Peak position', 'büyük: en geniş yer uca kayar': 'higher: the widest part moves to the tip', 'Kalkış': 'Lift', 'dümdüz olmasın diye iç kenar kalkar': 'inner edge lifts so it is not flat', 'Hilal': 'Crescent', 'Izgara': 'Grid', 'UV, alfa, çıkış': 'UV, alpha, output',
 'Dış yarıçap': 'Outer radius', 'Kabarma': 'Bulge', 'Çevre': 'Around', 'Halka': 'Ring', 'Kapsam': 'Coverage', 'tepeden eteğe': 'from top to skirt', 'Kat': 'Rings', 'Küre dilimi': 'Sphere cap', 'Alt yarıçap': 'Bottom radius', 'Üst yarıçap': 'Top radius', 'Açılma': 'Flare', 'Salınım': 'Wobble', 'UV kayması; tam sayı kalsın': 'UV shift; keep it a whole number', 'Huni': 'Funnel',
 'Kabarcık': 'Lumps', 'yarıçapa oranla': 'relative to the radius', 'Bölme': 'Subdivisions', 'Zaman': 'Time', 'Kabarcık: 1 - uzaklık²': 'Lumps: 1 - distance²',
 # yuzey
 'Birikme': 'Buildup', 'Yön': 'Direction', 'kar (0,0,1); yosun: nemli yan': 'snow (0,0,1); moss: the damp side', 'En dik': 'Steepest', 'yönden bu kadar sapan yüzde tutmaz': 'does not stick to faces this far from the direction', 'Geçiş': 'Falloff', 'Dağınıklık': 'Patchiness', 'Leke boyu': 'Patch size', 'Siper': 'Shelter', 'Siper uzaklığı': 'Shelter distance', 'bu yakınlıkta üstü kapalıysa birikmez; 0: kapalı': 'no buildup if covered within this distance; 0: off', 'Eşit ağ': 'Even mesh', 'örtü kapalı ağdan eşit aralıkla yeniden örülür; açık ağda kapat': 'the cover is remeshed evenly from a closed mesh; turn off for open meshes', 'Karo': 'Cell size', 'eşit ağda örgü aralığı': 'grid spacing of the even mesh', 'eşit ağ kapalıyken; her artış üçgeni 4 katlar': 'when Even mesh is off; each step gives 4x triangles', 'Gövde: maske rengi': 'Body: mask colour', 'Örtü ağı ve maske': 'Cover mesh and mask',
 # ornek_kopru
 'Köprü': 'Bridge', 'Uzunluk': 'Length', 'direkten direğe': 'pole to pole', 'ortadaki çöküş': 'drop in the middle', 'Tahta sayısı': 'Plank count', 'Korkuluk yüksekliği': 'Rail height', 'Halatlar': 'Ropes', 'Halat yarıçapı': 'Rope radius', 'Askı aralığı': 'Hanger every', 'iki dikey halat arasındaki tahta sayısı': 'planks between two vertical ropes', 'Halat': 'Rope', 'Malzemeler': 'Materials', '0 = fabrika çıkışı': '0 = factory new',
 'Bu uzunluk için tahta çok fazla: üst üste biner ya da incecik kalır': 'Too many planks for this length: they overlap or turn into slivers', 'Sarkma eğrisi': 'Sag curve', 'Dizim': 'Planks', 'Uzun halatlar': 'Long ropes', 'Askılar': 'Hangers', 'Direkler ve gergiler': 'Posts and stays',
}
OZEL = {                                       # tree name -> words that mean something else there
 'GN_Katman': {'Eğim': 'Max slope'}, 'GN_Dagit': {'Eğim': 'Max slope'},
 'GN_Kaynastir': {'Kaynak': 'Fuse'},
 'GN_Kaya': {'Boy': 'Size'},
 'GN_VFX_Slash': {'Boy dilim': 'Length segments'},
 'GN_VFX_Girdap': {'Eğim': 'Twist'},
 'GN_VFX_Patlama': {'Sıklık': 'Frequency'},
}
for _tr, _en in (('Büyük', 'Large'), ('Orta', 'Medium'), ('Küçük', 'Small')):                 # dagit: three layers, the same settings
    EN[_tr] = _en
    for _a, _b in (('yarıçap', 'radius'), ('sıklık', 'density'), ('en dik', 'max slope'), ('alt yükseklik', 'min altitude'), ('üst yükseklik', 'max altitude'), ('yol payı', 'path margin'), ('ölçek alt', 'min scale'), ('ölçek üst', 'max scale'), ('öbek', 'clumping')):
        EN[_tr + ' ' + _a] = _en + ' ' + _b
