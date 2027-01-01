[English](#english) · [Türkçe](#turkce)

![genel](render_34_on.png)
![stand](render_stand.png)
![burun](render_yakin_1.png)
![kuyruk](render_yakin_2.png)

![parçalar](render_parcalar.png)
![geçmeler](render_montaj.png)

<a id="english"></a>

# Bayraktar TB2 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

A 1:70 static display model of the Baykar Bayraktar TB2 unmanned aircraft. Not an official product; drawn as a hobby. It shows the exterior only. It has not been printed or tried yet.

The wing pylons are empty. The model stands on the stand on its three wheels.

## Size

| | Real | Model |
|---|---|---|
| Span | 12 m | 171 mm |
| Length (without probe) | 6.5 m | 93 mm (107 mm with probe) |
| Height | 2.2 m | 32 mm |

Stand 88 x 52 x 8 mm.

## Details

In the print: pointed nose and upper nose cover, spine lines and air intake, side hatches and dots, engine cowling, side cylinder covers and louvres, exhaust, mushroom antennas under the nose, flat antennas on the nose sides, spine and belly antennas, camera ball with dark lens, nose probe, flap and aileron gaps, wing hatches, hinge and actuator fairings, four empty pylons, wing tip light, twin tail booms, inverted V tail, rudder hinge line and inner flaps, two-blade pusher propeller, nose gear (scissor, rim) and sprung main gear.

In the colour files only (OBJ/GLB): flags, roundel on the engine cowling, light grey body colour, red bands on the booms, "DİKKAT PERVANE / DANGER PROPELLER" and "BAYRAKTAR TB2" lettering (letters 1-1.3 mm, will not print), blade tips, tyres, dark glossy camera glass. The main surface colour in the render is about sRGB 190/193/198.

## Parts

| File (renksiz_STL) | Part | Face on the bed |
|---|---|---|
| 1_govde_ust | upper fuselage, wing roots, booms | cut face |
| 2_govde_alt | lower fuselage, camera ball | cut face (upside down) |
| 3_kanat_sol, 4_kanat_sag | outer wings | joint face (stand upright) |
| 5_kuyruk | inverted V tail, one piece | trailing edge |
| 6_pervane | propeller | front face |
| 7_burun_takimi | nose landing gear | side face |
| 8_ana_takim | main gear strut, one piece | flat face |
| 9_ana_tekerler | two identical wheels (outer face closed, blind socket) | outer face |
| 10_pimler_sonda | 2 fuselage keys, propeller shaft, nose probe | side face |
| 11_stand_tabani | base | underside |

Parts are already in print orientation inside the STL files; do not rotate them. All fit a 180 x 180 x 180 mm bed.

## Printing

- FDM, 0.4 mm nozzle, 0.12 mm layers, 3 walls, supports on only for `6_pervane`, off for all other parts ([BASKI.md](BASKI.md)).
- 1_govde_ust and 2_govde_alt at 100% infill. Otherwise the centre of gravity may shift back and the model may sit on its tail.
- The wings print upright (66 mm tall, 3.6 mm at the thickest). At least 5 mm brim and a slow outer wall (20-30 mm/s).
- Use a brim on the propeller, gear, wheels and pins.
- Keep thin wall detection on. Thickness drops below 0.4 mm at trailing edges, at the sharp edges of the cut face and at the bottom of some panel lines.

## Joints

There is 0.13 mm clearance on each side. The wall around sockets is at least 0.6 mm. If tight, sand the pin lightly.

- The fuselage keys and propeller shaft have one notched corner. The front key is narrow and tall, the rear key wide and low; they do not fit each other's sockets.
- The left wing has two pins, the right wing one wide notched pin. A wing does not fit on the other side or upside down.
- The front end of the tail tongues has a notch.
- The nose and main gear pins are different sizes.
- The two wheels are identical; the closed face goes outward.

## Assembly

1. Fit the two keys into the sockets of the lower fuselage (the notch lines up with the notch in the socket), then close the upper fuselage and glue.
2. Fit the nose probe to the tip of the nose.
3. Fit the propeller shaft behind the engine and slide the propeller on.
4. Lower the tail straight down onto the booms, the face with hinge lines outward and the notched end of the tongues forward.
5. Push the wings onto the pins on the fuselage from the side and glue.
6. Glue the nose gear (scissor at the back) and the main gear strut under the fuselage.
7. Slide the wheels onto the axles.
8. Lower the aircraft onto the base so the wheels sit in the three sockets.

## Estimates and deviations

- Of the official dimensions, span and length were taken from a Baykar information board and height from secondary sources. Fuselage sections, wing chord and tail and gear positions were scaled by eye from the three-view drawing on Commons. The drawing is not official.
- The main wheels are about 4 mm further back than real so the model does not sit on its tail. By calculation the centre of gravity is 3 mm ahead of the main wheels and 10% of the load falls on the nose wheel.
- To be printable, the booms, wheels, gear struts, pylons and probe are thicker than scale. Wing dihedral was taken as 4 degrees.
- Pylon positions, antennas, hatches and hinge fairings are approximate.
- The position of the engine cowling roundel is from a runway photo. The wing roundel was not added because it could not be confirmed from a photo.
- No company logo was added.

## Sources

- https://commons.wikimedia.org/wiki/File:Bayraktar-TB2-draw.svg
- https://commons.wikimedia.org/wiki/File:Bayraktar_TB2_Runway.jpg
- https://commons.wikimedia.org/wiki/File:Baykar_Bayraktar_TB2_TEKNOFEST_2022.jpg
- https://commons.wikimedia.org/wiki/File:Bayraktar_TB2_S-%C4%B0HA,_Teknofest_2019.jpg
- https://commons.wikimedia.org/wiki/File:Bayraktar_TB2_S-IHA_TurkishArmy_Teknofest2021_(2).jpg (dimension board)
- https://www.Wikipedia.org/wiki/Bayraktar_TB2

The images were only viewed on screen, not downloaded.

## Regenerating

    python tb2.py .
    blender --background --factory-startup --python tb2_blender.py -- .

Python needs `manifold3d` and `numpy`. The lettering uses Arial Bold from Windows.

## Credits

Made by [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) and [Slimoo-Official](https://github.com/Slimoo-Official).

## License

Code is MIT (LICENSE), models and images are CC BY 4.0 (LICENSE-MODELS).

---

<a id="turkce"></a>

# Bayraktar TB2 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

Baykar Bayraktar TB2 insansız hava aracının 1:70 ölçekli durağan sergi maketi. Resmî ürün değildir, hobi amaçlı çizilmiştir. Yalnız dış görünüşü gösterir. Henüz basılıp denenmedi.

Kanat askıları boştur. Maket standda üç tekerleğinin üstünde durur.

## Ölçü

| | Gerçek | Maket |
|---|---|---|
| Açıklık | 12 m | 171 mm |
| Boy (sonda hariç) | 6,5 m | 93 mm (sondayla 107 mm) |
| Yükseklik | 2,2 m | 32 mm |

Stand 88 x 52 x 8 mm.

## Ayrıntılar

Baskıda çıkanlar: sivri burun ve burun üst kapağı, sırt çizgileri ve hava girişi, yan kapaklar ve noktalar, motor kaportası, yan silindir kapakları ve panjurları, egzoz, burun altı mantar antenler, burun yanı düz antenler, sırt ve karın antenleri, koyu mercekli kamera küresi, burun sondası, flap ve kanatçık ayrımları, kanat kapakları, menteşe ve eyleyici kaportaları, dört boş askı, kanat ucu ışığı, ikiz kuyruk kirişi, ters V kuyruk, dümen menteşe hattı ve iç kapakçıkları, iki palalı itici pervane, burun takımı (makas, jant) ve yaylı ana takım.

Yalnız renkli dosyalarda (OBJ/GLB): bayraklar, motor kaportası kokardı, açık gri gövde rengi, kirişlerdeki kırmızı bantlar, "DİKKAT PERVANE / DANGER PROPELLER" ve "BAYRAKTAR TB2" yazıları (harf 1-1,3 mm, baskıda çıkmaz), pala uçları, lastikler, koyu parlak kamera camı. Ana yüzey rengi renderda yaklaşık sRGB 190/193/198'dir.

## Parçalar

| Dosya (renksiz_STL) | Parça | Tablaya gelen yüz |
|---|---|---|
| 1_govde_ust | gövde üstü, kanat kökleri, kirişler | kesim yüzü |
| 2_govde_alt | gövde altı, kamera küresi | kesim yüzü (ters) |
| 3_kanat_sol, 4_kanat_sag | dış kanatlar | ek yüzü (dik durur) |
| 5_kuyruk | ters V kuyruk, tek parça | firar kenarı |
| 6_pervane | pervane | ön yüz |
| 7_burun_takimi | burun iniş takımı | yan yüz |
| 8_ana_takim | ana takım dikmesi, tek parça | düz yüz |
| 9_ana_tekerler | iki aynı tekerlek (dış yüz kapalı, yuva kör) | dış yüz |
| 10_pimler_sonda | 2 gövde kaması, pervane mili, burun sondası | yan yüz |
| 11_stand_tabani | taban | alt yüz |

Parçalar STL içinde baskı yönünde durur, döndürmeyin. Hepsi 180 x 180 x 180 mm tablaya sığar.

## Baskı

- FDM, 0,4 mm nozül, 0,12 mm katman, 3 duvar, destek yalnız `6_pervane` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)).
- 1_govde_ust ve 2_govde_alt %100 dolgu. Yoksa ağırlık merkezi geriye kayıp maket kuyruğuna oturabilir.
- Kanatlar dik basılır (66 mm yüksek, en kalın yeri 3,6 mm). En az 5 mm brim ve yavaş dış duvar (20-30 mm/s).
- Pervane, takımlar, tekerlekler ve pimlerde brim kullanın.
- İnce duvar algılama açık olsun. Firar kenarlarında, kesim yüzünün keskin kenarlarında ve bazı panel çizgisi diplerinde kalınlık 0,4 mm'nin altına iner.

## Geçmeler

Her yanda 0,13 mm boşluk vardır. Yuva çevresinde cidar en az 0,6 mm'dir. Sıkı gelirse pimi hafifçe zımparalayın.

- Gövde kamaları ve pervane milinin bir köşesi çentiklidir. Ön kama dar ve yüksek, arka kama geniş ve alçaktır; birbirinin yuvasına girmez.
- Sol kanatta iki pim, sağ kanatta tek geniş çentikli pim vardır. Kanat karşı tarafa ya da baş aşağı oturmaz.
- Kuyruk dillerinin ön ucunda çentik vardır.
- Burun ve ana takım pimleri farklı ölçüdedir.
- İki tekerlek aynıdır, kapalı yüz dışa gelir.

## Montaj

1. Gövde altının yuvalarına iki kamayı takın (çentik, yuvadaki çentiğe gelecek), gövde üstünü kapatıp yapıştırın.
2. Burun sondasını burun ucuna takın.
3. Pervane milini motor arkasına takın, pervaneyi geçirin.
4. Kuyruğu kirişlerin üstünden dik indirin, menteşe çizgili dış yüz dışa, dillerin çentikli ucu öne.
5. Kanatları gövdedeki pimlere yandan itip yapıştırın.
6. Burun takımını (makas geride) ve ana takım dikmesini gövde altına yapıştırın.
7. Tekerlekleri dingillere geçirin.
8. Uçağı tabana indirin, tekerlekler üç yuvaya otursun.

## Tahminler ve sapmalar

- Resmî ölçülerden açıklık ve boy Baykar tanıtım panosundan, yükseklik ikincil kaynaklardan alındı. Gövde kesitleri, kanat veteri, kuyruk ve takım yerleri Commons'taki üç görünüş çiziminden göz kararı oranlandı. Çizim resmî değildir.
- Ana tekerlekler maket kuyruğuna oturmasın diye gerçeğinden yaklaşık 4 mm geridedir. Hesaba göre ağırlık merkezi ana tekerlerin 3 mm önünde, burun tekerine yükün %10'u biner.
- Basılabilsin diye kirişler, tekerlekler, takım dikmeleri, askılar ve sonda ölçeğinden kalındır. Kanat dihedrali 4 derece alındı.
- Askıların yeri, antenler, kapaklar ve menteşe kaportaları yaklaşıktır.
- Motor kaportası kokardının yeri pist fotoğrafından. Kanat kokardı fotoğrafla doğrulanamadığı için konmadı.
- Firma logosu konmadı.

## Kaynaklar

- https://commons.wikimedia.org/wiki/File:Bayraktar-TB2-draw.svg
- https://commons.wikimedia.org/wiki/File:Bayraktar_TB2_Runway.jpg
- https://commons.wikimedia.org/wiki/File:Baykar_Bayraktar_TB2_TEKNOFEST_2022.jpg
- https://commons.wikimedia.org/wiki/File:Bayraktar_TB2_S-%C4%B0HA,_Teknofest_2019.jpg
- https://commons.wikimedia.org/wiki/File:Bayraktar_TB2_S-IHA_TurkishArmy_Teknofest2021_(2).jpg (ölçü panosu)
- https://www.Wikipedia.org/wiki/Bayraktar_TB2

Görseller yalnız ekranda bakıldı, indirilmedi.

## Yeniden üretme

    python tb2.py .
    blender --background --factory-startup --python tb2_blender.py -- .

Python için `manifold3d` ve `numpy` gerekir. Yazılar Windows'taki Arial Bold'dan alınır.

## Emeği geçenler

Yapanlar: [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) ve [Slimoo-Official](https://github.com/Slimoo-Official).

## Lisans

Kod MIT (LICENSE), modeller ve görseller CC BY 4.0 (LICENSE-MODELS).
