"""
Jolly v3.1 - Stadbundid vedurspalikan fyrir Egilsstadi (stod 571 / BIEG)

Skraarnafn hja Claude er "jolly_v19" en thad er BARA vinnuheiti. Raunveruleg
utgafa er JOLLY_VERSION her ad nedan. Hun er prentud efst i hverri
keyrslu svo audvelt se ad sja hvada utgafa er i gangi.

SAGA I STUTTU MALI:
  v2.0  eiginleg spastadfesting (Jolly geymd og staðfest gegn maelingum)
  v2.3  thyngdir ser fyrir hverja breytu (hiti/vindur/att/urkoma/sky)
  v2.5  langtimasafn i manadarskiptar CSV (arstidaskilyrding)
  v2.6  vindatt fimmta breytan, hringlaga reikningur
  v2.7  restleidretting a Jolly sjalfri (safnstyring)
  v2.8  skilyrt bias (vindatt x dagur/nott) med shrinkage
  v3.0  urkomuthroskuldur (F1), adlagandi LR, bruun milli spalengdarholfa
  v3.1  skilyrt bias veikist med spalengd (attarspa ovissari langt fram),
        SSL-varaleid fyrir apis.is, einskiptis-hreinsun a mengadri sogu
  v3.2  OPINBERT api.vedur.is i stad apis.is (stod 4271) - raunhiti aftur,
        engin vottordsvandamal, raki+thrystingur+haest/laegst hiti fylgja
  v3.3  SPA-GREINING: prentar blondu vs restbias vs lokaspa fyrir eina
        klst, til ad finna hvers vegna Jolly tapar (greining, ekki lagfaering)
  v3.4  SPA-GREINING utvikkud: allar breytur + hrair medlimir, adeins fyrir
        LIDANDI stund svo haegt se ad bera beint saman vid maelingu
  v3.5  ROTIN FUNDIN: Jolly fekk bias lagt a TVISVAR vid mat (hun er geymd
        fullleidrett en var medhondlud eins og hrair medlimir). Thad var
        jakvaed afturvirkni sem let restbias vaxa og eydilagdi spana.
        Lagfaert + einskiptis-hreinsun a menguðu jolly_bias.
  v3.6  FALL-EINKUNN: likan sem er oreglulega skakkt (> FAIL_RATIO x besta)
        faer 0 vaegi en er AFRAM MAELT og kemst inn aftur eftir 3 godar
        spar i rod. Maelt a leidrettu MAE svo stodug hlutdraegni - sem
        bias lagar - se ekki refsad.
  v3.7  METAR-VILLA LAGFAERD: vid tokum obs[-1] sem "nyjustu" faerslu en
        aviationweather skilar nyjustu FYRST, svo vid fengum alltaf 24 klst
        gamla skyjahulu. Jolly laerdi skyjahulu af gaerdeginum. Nu radad
        eftir tima + vidvorun ef gognin eru eldri en 3 klst.
  v3.8  TVENNT: (1) SANNLEIKSMAELIR - hlaupandi 24 klst gluggi a HRAUM
        tolum, oblekkjanlegur, svo vid sjaum hvort skill-taflan logi.
        (2) TILRAUN: restleidretting EKKI notud (APPLY_JOLLY_RESIDUAL=False)
        thvi hun rann i thakid og gerdi Jolly verri en medaltal medlima.
        Hun er laerd afram svo vid sjaum hver raunveruleg skekkja er.
  v3.9  SANNLEIKSMAELIR baettur: synir NU BAEDI samanburd vid HRAA medlimi
        (er Jolly betri en likan ur kassanum?) OG vid LEIDRETTA medlimi
        (baetir blondun einhverju vid MOS a einu likani?). Fyrri utgafa bar
        adeins hraa medlimi vid leidretta Jolly - ojafn samanburdur.
  v4.0  NAKVAEMNI FRAM YFIR ALLT:
        - Sannleiksmaelirinn notar NU NAKVAEMLEGA sama bias-fall og spain
          (member_bias), svo samanburdurinn se hnitmiadadur.
        - THRIHYRNINGSVORN: hropar sjalfkrafa ef Jolly verdur verri en
          medaltal medlima sinna - thad er staerdfraedilega omogulegt.
        - SUNDURLIDUN eftir vindatt x dagur/nott, thvi medaltal fela mynstur.
        - TILRAUN: hita-bias a medlimi SLOKKT (APPLY_MEMBER_BIAS) thvi
          maelingar syndu ad thad gerdi 8 af 9 likonum verri.
  v4.1  SKILYRTAR THYNGDIR - staersta breytingin hingad til:
        Ekki bara "hver er bestur i hita" heldur "hver er bestur i hita I
        NORDANATT AD NOTTU". Thyngdir laerast per reit med shrinkage
        (thunnur reitur fellur a almennu thyngdirnar). Fall-einkunn gildir
        LIKA per reit - likan sem er onytt i einni att heldur vaegi i
        annarri. URKOMA faer sinn eigin reit: att x THRYSTITHROUN
        (fall/jafn/ris) thvi urkoma raest af synoptiskri thvingun, ekki
        solarhringssveiflu.
  v4.2  THRIHYRNINGSVORNIN LAGFAERD: bar adur vegna blondu vid OVEGID
        medaltal - ekki gild ojafna. Notar nu raunverulegar thyngdir Jolly.
        + KRUFNING: synir EINA stadfestingu i heild (hver medlimur, thyngd,
        reiknud blanda, geymd Jolly-spa) svo se haegt ad sja hvort geymda
        gildid passi vid blonduna. Vornin greip a skyi og vindi 19.ag.
  v6.2  SKY FAER SOMU VARNIR OG HITI/VINDUR/ATT: djup rannsokn (notandi
        bad um allar naudsynlegar breytingar) fann ad correct_cloud() var
        eina leidrettingin an spalengdar-deyfingar OG an thaks - hun beitti
        fullum shift oheft, oad thvi hve langt var spad. Liklega skyring a
        thvi ad sky hefur verid versta breytan vid ALLAR spalengdir samtimis.
        Lagfaert: (1) CLOUD_LEAD_TRUST - deyfing eins og member_bias.
        (2) CLOUD_SHIFT_CAP (35 stig) sem oryggisnet. (3) SKYJAKORT prentun,
        fyrsta sinn synilegt hvada flokkar/likon eru ad leidretta hvad.
        Profad: stutt lead nanast oskert, langt lead verulega deyft,
        utlagi rett gripinn af thaki.
        AUK THESS: cron faerdur ur '5' i '17' eftir hverja klst svo minni
        likur seu a ad GitHub sleppi keyrslum a toppalagstima.
  v6.3  HITI FAER SITT ANNAD LAG - ENDURTEKNING A v5.6, I THETTA SINN RETT.
        Vikuleg samanburdur (6.->13.sept) synir sky og att bata gifurlega
        (-100%->-2/-7%, -100%->-22/-10%) eftir ad hafa fengid BAEDI login
        (skilyrt bias OG restleidretting). Hiti var eina breytan an
        skilyrts bias - SKILYRT HITABIAS hefur reiknad gognin allan
        timann an thess ad theim se beitt (APPLY_MEMBER_BIAS['hiti']=False).
        member_bias(hiti) ENDURVIRKJUD vid 24/48klst.
        LYKILMUNUR FRA v5.6: tha var BIL milli thess ad kveikja a
        member_bias og ad nullstilla restbias - restbias helt afram ad
        beita STORRI leidrettingu sem miðadist vid oleidretta medlimi,
        OFAN A nyju skilyrtu leidretinguna, i marga daga - tvofeldun.
        NUNA: HREINSUN v6.3 a jolly_bias(hiti) vid 24/48klst keyrir i
        SOMU utgafu og virkjunin - ENGINN gluggi fyrir tvofeldingu.
        Profad: virkjun rett afmorkud vid 24/48 (1-12klst osnert),
        hreinsun og virkjun gerast SAMTIMIS i somu keyrslu.
  v6.4  ROTIN AD 48KLST HITA FUNDIN: restbias var LOKUD LYKKJA MED TOF.
        Hun laerdi af villu BIRTU spárinnar (b <- b + a(-err)) - en vid 48klst
        var spain sem sannreyndist nuna gefin ut fyrir 48 klst med GOMLU b.
        Reglan ser ekki ahrif eigin breytinga fyrr en 48 uppfaerslum sidar,
        skytur yfir og sveiflast. Hermun med nakvaemri reglu: rett gildi vid
        1-6klst, sveifla milli -4 og +4 vid 24/48klst. Passar vid logga:
        +2.44 -> -3.85, og Jolly 2.47 medan HVER medlimur var 0.72-0.96.
        Hreinsanir v5.9/v6.3 gatu aldrei lagad thetta - thaer settu hana
        bara a byrjunarreit sveiflunnar.
        LAGFAERT: restbias(hiti) sem var BEITT er skrad vid utgafu (rb_hiti ->
        forecast_archive slot["rb"]) og restbias laerir nu af villu
        BLONDUNNAR (birt villa - rb) - fast mark, opin lykkja, sama form og
        medlima-bias. Hermun: rett gildi vid ALLAR tofur. Ovirkar breytur
        (vindur/att/sky) nota somu opnu reglu - gamla reglan lagdi villuna
        saman endalaust, sem var orsok "a thakinu" vidvarananna thar.
        Eldri faerslur an rb: hiti-restbias bidur (<= 48 klst).
        Einskiptis: jolly_bias(hiti) vid 12/24/48klst nullstillt (sveifluleif).
  v6.5  FYRSTA BREYTINGIN SEM ER PROFUD A FORTIDINNI ADUR EN HUN FER I LOFTID.
        Nytt verkfaeri: backtest.py endurspilar blondunaradferdir a
        langtimasafninu (verify/*.csv) med ORSAKASAMHENGI - til ad spa fyrir
        (t, L) eru adeins notud por sannreynd fyrir utgafutima t-L.
        Nidurstada: einfalt medaltal HRAU likananna slaer birta Jolly-spa i
        hita a ollum spalengdum (sidustu 2 vikur @24klst: 1.14 a moti 1.53).
        Bæði restbias og medlima-bias gera hitablonduna VERRI. Bædi slokkt
        fyrir hita. Vindur/att/sky obreytt - thar hjalpar leidrettingin.
        Einnig fundid: MAELD URKOMA er 0% skrad i ollu safninu - urkomuspain
        hefur aldrei verid sannreynd. Naesta verk.
  v6.6  NOWCASTING (profad med endurspilun adur en thad for i loftid).
        Fravik nyjustu hitamaelingar fra HRAU medaltali likana a maelitima er
        lagt a spalengdir < 6 klst og dvinar med exp(-aldur/6 klst). Maeling
        eldri en 3 klst er ekki notud. Endurspilun (225-266 por per spalengd):
        @1klst 1.31 -> 0.63 (ny maeling), 1.27 -> 0.87 (1 klst gomul),
        @3klst 1.28 -> 1.02. Aldrei verra a neinni spalengd.
        Kyrrar/heidskirar naetur einnig profadar: of fa tilvik (5-17) til ad
        daema - endurtaka i vetur.
  v6.7  URKOMA LOKSINS MAELD. Sjalfvirka stodin 4271 (api.vedur.is) skilar
        r=null - hun hefur engan urkomumaeli. Langtimasafnid: 0% skrad urkoma
        i 26.586 linum, urkomuspain aldrei sannreynd, urkomuthyngdir byggdu
        a engu. Nu sott ur stod 571 (sami stadur, xmlweather, R = mm sidustu
        klst). 4271 skrifar ekki lengur yfir urkomu med tomu gildi.
  v6.8  SKY - profad med endurspilun (390-403 por per spalengd) adur en inn.
        (1) Flokkaleidretting (cloud_map) SLOKKT: flöt bias per likan er betri
        a OLLUM spalengdum. (2) SKYJA-NOWCAST: fravik nyjustu METAR-hulu fra
        leidrettri blondu, dvinar exp(-aldur/6), spalengdir < 12 klst.
        Endurspilun, birt Jolly -> ny adferd (MAE %):
          1kl 30.7->19.8 | 3kl 32.2->24.7 | 6kl 32.4->27.8
          12kl 34.6->31.0 | 24kl 34.4->32.2 | 48kl 33.7->28.9
  v6.9  SKYJALOG SKRAD (engin breyting a spa). Lag/mid/ha sky hvers likans
        vistud i spasafn og langtimasafn (cl/cm/ch_fc), auk skyjahaedar
        (cb_ob) og hvort METAR se sjalfvirkt (auto_ob) eda NCD (ncd_ob).
        Grunur: sjalfvirkur maelir ser ekki há sky, svo likan sem spair
        bliku rettilega faer refsingu. Eftir ~2 vikur profar endurspilun
        adrar samlagningar (an hárra skýja, vegin há sky).
  v7.0  VINDKVIDUR SKRADAR. Jolly spadi kvidum (medaltal hrárra likana) og
        stod 4271 maeldi thaer (fg), en thetta tvennt var ALDREI borid saman.
        Nu vistud i spasafn og langtimasafn (g_fc, g_ob) fyrir hvert likan og
        Jolly. Engin breyting a spa - endurspilun eftir ~2 vikur.
  v7.1  THRYSTINGUR. (1) VILLA: thrystithroun (dp_h) var TOM i 100% faerslna -
        leitad var ad 'surface_pressure' en lyklarnir heita t.d.
        'surface_pressure_ecmwf'. Urkomureitirnir (att x fall/jafn/ris) hafa
        thvi aldrei virkad. Nu reiknad ur medaltali likana (pressure_msl).
        (2) Skrad i langtimasafn: spa per likan (pm/ps_fc), maeling stodvar
        (pr_ob), spad og maelt thrystiþroun (dp_fc, dp_ob).
        (3) Jolly spair thrystingi sjalf (tilraun 1): medaltal likana + fravik
        nyjustu maelingar, dvinar a ~24 klst. Sannreynt fra fyrsta degi.
  v7.2  KRUFNING THEKKIR SKYJA-NOWCAST. Hun bar geymda Jolly-spa saman vid
        blonduna, en sidan v6.8 faerir METAR-nowcast birta spa visvitandi fra
        blondunni (t.d. blanda 89%, METAR 75% -> birt 74%). Folsk vidvorun.
        Nu skrad (nc_sky -> slot "ncs") og dregid fra i krufningu.
        + VINDATT I LOGNI EKKI LAERD: langtimasafnid syndi attarvillu 78° vid
        <1 m/s og 52° vid 1-2 m/s (tilviljun), 20° vid >5 m/s. Att nu adeins
        sannreynd/laerd vid maeldan vind >= 2 m/s (ATT_MIN_WS, WMO-venja).
        + 7 DAGA TAFLA: raunverulegt MAE (Jolly / medaltal / besta) beint ur
        langtimasafni, thvi hlaupandi medaltolin voru ordin villandi.
  v7.3  SANNREYNT MED NAKVAEMU MAELINGUNNI. Gildistimi var sannreyndur um
        leid og METAR birtist og merktur buinn; 4271-maelingin (aukastafir,
        thrystingur, kvidur) kom ~1 klst sidar og var aldrei notud. Afleidingar:
        82% sannreyndra hitamaelinga voru HEILAR GRADUR (+-0.3° sud i allan
        laerdom), og pr_ob / dp_ob / g_ob voru 0% fyllt. Nu er bedid eftir
        4271 i allt ad 3 klst (OBS_WAIT_HOURS), svo METAR ef stodin dettur ut.
  v7.4  VINDUR - profad med endurspilun. (1) Medlima-leidretting a vindi
        SLOKKT: ostodug (+-0.05 m/s eftir timabili), og birt Jolly var VERST
        allra adferda vid 6-48 klst. (2) VIND-NOWCAST: fravik maelingar fra
        hrau medaltali, tau 3 klst, spalengdir < 12 klst. Sidan 15.sept:
          Jolly -> ny: 1kl 1.16->1.08 | 6kl 1.19->1.09 | 24kl 1.35->1.18 | 48kl 1.56->1.41
        (3) "restbias VEX" vidvorun adeins fyrir VIRKAR leidrettingar.
  v7.5  VINDATT - profad med endurspilun (adeins vindur >= 2 m/s).
        + 7 daga tafla synir yr.no (metno) og vedur.is (harmonie) serstaklega.
        (1) VILLA: attarblandan notadi flata b["att"] FRAMHJA APPLY_MEMBER_BIAS;
        rettu, rofavirdu gildin (cd_) voru reiknud en ekki notud. Lagad.
        (2) Leidretting per likan SLOKKT - ostodug eins og fyrir hita og vind.
        (3) Hvert likan vegid med EIGIN spadum vindhrada: likan sem spair
        8 m/s hefur areidanlegri att en likan sem spair 1 m/s.
        Endurspilun, allt timabilid, Jolly -> ny (gradur):
          1kl 23.4->22.4 | 6kl 26.0->22.7 | 24kl 26.6->22.0 | 48kl 31.3->26.2
  v7.6  URKOMUSTUDLAR SLOKKTIR. Laerdir af ~2 dogum af maelingum, allt ad x6.7,
        og foru FRAMHJA APPLY_MEMBER_BIAS. Spain fyrir 1. okt: 56 mm, likonin
        10-25 mm, hamark klst 10.8 mm a moti 6.6 hja blautasta likaninu.
        Nu studull 1 (hra likon); ef endurvirkjad seinna, thak [0.5, 2.0].
        + Restbias-studull a blonduna (merktur "alltaf notadur", allt ad
        x1.47) og laerdur throskuldur einnig slokktir - TVOFOLD margfoldun.
        Studlarnir laera afram i bakgrunni; endurspilun thegar gogn leyfa.
  v7.7  VAEGI - endurspilun a 6 vaegisadferdum. (1) Ekkert likan hent alveg
        ut (MODEL_DROP_ENABLED=False): "besta likanid eitt" var alltaf verst,
        og skyjathyngdir hofdu hrunid i 3 likon. (2) Hiti: thyngdir i 5. veldi
        (skarpt). Sidustu vikur: 6kl 1.20->1.07 | 24kl 1.32->1.19 | 48kl
        1.23->1.17 - gatid a moti vedur.is. Vindur/att/sky: vaegi skiptir
        engu marki, haldast mild (1/MAE).
  v7.8  hourly_past: lidnar klst dagsins eins og theim var spad (ur spasafni,
        stysta spalengd) - svo "Naestu dagar" geti synt lidin timabil daufar.
  v7.9  HITI EFTIR ADSTAEDUM. Greining: spadur vindhradi skyrir 17% af villu-
        dreifni (logn: likon 1.0° of hly; >7 m/s: 0.9° of kold), kyrrar heid-
        skirar naetur verstar (+1.25°). Ridge-leidretting (vindur, logn, ský,
        nott, dagur, kyrr-heidskir-nott, thrystithroun) laerd i hverri keyrslu
        ur langtimasafni. Nowcast midar vid leidretta blondu og nær <12 klst.
        Endurspilun fra 26.sept (Jolly i dag -> ny):
          1kl 0.54 | 6kl 1.05->0.90 | 12kl 1.11->0.97 | 24kl 1.08->1.00 | 48kl 1.07->0.98
        Slaer vedur.is OG yr.no a ollum spalengdum i thessu urtaki.
  v8.0  (1) LIFANDI URKOMUSTUDULL EFTIR ATT, med SA-regnskugga i forgrunni:
        i suðaustanatt maelist adeins ~55% af urkomu likananna. Studull per att
        (8 attir) = (maelt+5)/(spad+5) sidustu 120 daga, endurmetinn i HVERRI
        keyrslu (laert af medlimum, ekki Jolly - engin endurgjafarlykkja),
        takmarkadur 0.3-1.2. Ortrygg endurspilun fra 1.okt (studlar adeins ur
        fortidinni): urkomuvilla 1kl 0.116->0.091 | 6kl 0.108->0.083 |
        24kl 0.119->0.099 (SA eingongu: 0.100 | 0.092 | 0.109).
        (2) VINDVAEGI UR LANGTIMASAFNI: vaegi = (1/RMSE sidustu 30 d)^6 per
        likan og spalengd. Endurspilun fra 15.sept (blanda an nowcast):
        6kl 1.28->1.22 | 12kl 1.28->1.25 | 24kl 1.40->1.31 | 48kl 1.53->1.45,
        betra i badum helmingum urtaksins. Nowcast vinds midar vid sama vaegi.
  v8.1  KVIDUR: adur hratt medaltal likana (DMI/KNMI +1.3 m/s of hvass, of
        lagt i haegvidri, spad >=12 m/s raettist adeins i 2/3 tilvika).
        Nu: (a) vaegi = (1/RMSE 30 d)^6 per likan og spalengd, (b) lifandi
        kvordun maelt = a + b*blanda (+ c*vindspa Jolly a 1-3 klst), laerd i
        hverri keyrslu ur sidustu 30 dogum. Ortrygg endurspilun fra 25.sept:
        MAE 1kl 1.79->1.24 | 6kl 1.75->1.54 | 24kl 2.01->1.66 | 48kl 2.37->1.93;
        "spad >=12 m/s" for ur 14 i 6 tilvik @6kl.
  v8.2  SAMANTEKT: docs/data/summary.json skrifud i hverri keyrslu (arangur
        sidustu 14 daga: Jolly / vedur.is / yr.no / medaltal hnattlikana) fyrir
        Um-siduna. Engin breyting a spanni sjalfri.
  v8.3  URKOMUGERD: snjor/slydda/rigning akvardad ut fra VOTLUKULUHITA (hiti +
        daggarmark) i stad hita eingongu. Adur: snjor adeins <= -0.5 (vefur:
        <= -1), svo 24.okt synd slydda/rigning medan snjoadi vid -0.5..+0.8 i
        mettudu lofti. Ein regla fyrir takn, texta og vef (hourly.ptype).
        LIFANDI MORK: METAR-vedurkodi (SN/RA/DZ...) vistadur i ptype_history.json
        og mork snjos/rigningar laerd ur honum. Nowcast: fyrstu 2 klst fylgja
        urkomugerd sem maelist nuna.
  v8.4  RAKI VARANLEGA SKRADUR (aeins gagnasofnun, spain obreytt): langtimasafnid
        faer daggarmark og rakastig (spad og maelt), votlukuluhita (maelt),
        urkomugerd (spad og maelt ur METAR) og arstid (haust/vetur/vor/sumar).
        Spasafnid geymir daggarmark/raka hvers likans og Jolly. Daggarmark
        stodvar 4271 (aukastafir) er nu ekki yfirskrifad med heiltolu METAR.
        Grunnur fyrir arstida- og adstaedubundna leidrettingu.
  v8.5  METDAGAR: docs/data/records.json skrifud i hverri keyrslu ur
        langtimasafninu (maelingar): heitasti, kaldasti, hvassasti (mesta
        kvida) og urkomumesti dagur - fra upphafi og fyrir hvern almanaksmanud
        (oll ar). Forsidan synir thetta nedst. Spain obreytt.
  v8.6  HNJUKATHEYR - GAGNASOFNUN (spain obreytt): i hverri keyrslu er saektur
        vindur og hiti i 850 hPa (~1500 m) yfir Egilsstodum og sjavarmals-
        thrystingur vid Kirkjubaejarklaustur (ECMWF). Thrystimunur Klaustur-
        Egilsstadir + haloftavindur eru visar a hnjukatheyr. Geymt i spasafni
        og langtimasafni (ws850_fc, wd850_fc, t850_fc, dpk_fc).
        Endurspilun 10.sept-3.nov a sogulegum spam syndi ad leidretting a
        thessum grunni baetti EKKI spana enn (of fa tilvik) - thvi bara
        sofnun i bili; endurmetid thegar fleiri hnjukatheysdagar hafa safnast.
  v8.7  hourly_obs: maelingar lidinna klukkustunda dagsins sendar med spanni
        svo "Naestu dagar" synir raunverulegan hita i dag (adur: gamla spain).
  v8.8  URKOMUGERD laerir lika af SLYDDU: snjomork laerd ur snjo a moti
        slyddu/rigningu, rigningarmork ur snjo+slyddu a moti rigningu. Adur var
        slyddu sleppt. Nottina 8.-9.nov maeldist slydda vid Tw 0.0-0.2, sem eldri
        mork (snjor <= 0.6) hefdu kallad snjo.
  v8.9  METDAGAR uppfaerast strax: adur taldist dagur ekki med fyrr en 20 klst
        voru maeldar, svo nytt met (t.d. -7.6 ad morgni 10.nov) birtist ekki
        fyrr en um kvoldid. Nu telst hver maeld klukkustund strax.
  v9.0  METDAGAR: klukkustund metsins skrad ("t") svo forsidan geti synt
        "nytt met" i 24 klst fra thvi metid fell - baedi a metum fra upphafi
        og manadarmetum. "nd" = fjoldi daga med gogn i manudinum (manadarmet
        eru ekki merkt ny fyrstu dagana, thegar allt er "met").
  v9.1  HITALEIDRETTING SER VINDATT: v7.9 sa adeins vindhrada og laerdi af
        hnjukathey (hvass S/V-vindur = likon of kold) ad ALLUR hvass vindur
        thydi +4°. Hvoss nordanatt 14.nov: spad +3.4° thegar oll likon syndu
        frost. Nu: tvaer nyjar breytur (vindur x sunnanthattur, vindur x
        nordanthattur) og minni lengt 300 -> 900 klst. Bakprof 1.okt-13.nov:
        hvoss N-att 2.2° -> 0.4°, heild 6kl 1.17->1.12, 12kl 1.23->1.19,
        24kl 1.29->1.25, 48kl 1.45->1.39.
  v9.2  OPEN-METEO ENDURREYNT: 13.-14.nov fell um 40% keyrslna thvi tenging vid
        Open-Meteo rann ut a tima (SSL handshake) og keyrslan hrundi. Nu er
        reynt allt ad 4 sinnum (10/20/40 sek bid) adur en gefist er upp.
  v9.3  SOLARNOTT I HITALEIDRETTINGU: "nott" var kl. 21-06 allt arid, en i
        november er dimmt fra um kl. 16 til 9 og kuldapollurinn styrkist med
        vetrinum. Nu er nott = sol meira en 2° undir sjondeildarhring og
        dagur = sol yfir 8°. Bakprof 10.sep-14.nov: heidskirar lognnaetur
        @6kl 1.31->1.28, @12kl 1.38->1.34; november @12kl 1.40->1.38;
        annad obreytt (heild 1.20).
        HRAGAGNASAFN: hver keyrsla skrifar eina thjappada skra i
        archive/AAAA-MM/DDTHH.json.gz (utan vefsidunnar, aldrei endurskrifud):
        hra spa hvers likans (allar breytur, allar klst 6 daga fram), spa
        Jolly, hvad hvert leidrettingarlag gerdi vid hitann, og hraar
        maelingar/METAR. Likan er adeins geymt thegar spa thess breytist
        ("same_as" visar annars a skrana med gognunum). Tilgangur: bakprof
        a ollum spalengdum adur en breytingar fara inn.
  v9.4  NOWCAST HITA MIDAR VID RETTA BLONDU: fravik nyjustu maelingar var
        reiknad a moti OVEGNU medaltali 7 likana en lagt ofan a VEGNA,
        leidretta blondu Jolly. Thegar likon eru osammala (15.nov kl 19:
        -3° til -11°) munar miklu: maelt -3.7°, Jolly syndi -1.4°. Nu er
        fravikid faert yfir a vegnu blonduna (fannst med nyja lagasafninu).
  v9.5  OPEN-METEO: LENGRA MILLIBIL + VARALEID. 18.-20.nov hrundu 8 keyrslur:
        Open-Meteo svaradi ekki (4 tilraunir a 1.5 min dugdu ekki) eda hafnadi
        "429 of margar beidnir" - kvotinn er a IP-tolu og GitHub-velar deila
        IP-tolum med odrum. Nu: (1) 6 tilraunir dreifdar a ~12 min,
        (2) ef allt bregst notar Jolly sidustu Open-Meteo gogn ur
        hragagnasafninu (mest 12 klst gomul) asamt nyjum gognum fra
        Vedurstofu, yr.no og maelingum - keyrslan hrynur ekki, og
        (3) skrain .om_fallback lætur GitHub raesa EINA nyja keyrslu a nyrri
        vel (likl. ny IP-tala) sem saekir fersk gogn.
  v9.6  ORYGGISNET UM LIKONIN: Jolly ma ekki fara meira en 1.5° ut fyrir bil
        likananna (hrar spar allra 9) a 3-5 klst og 1.0° fra 6 klst. Undir
        3 klst ekkert net, thvi nowcast fylgir nyjustu maelingu. Bakprof
        aug-nov: 6kl 1.31->1.28, 12kl 1.46->1.41, 24kl 1.56->1.51,
        48kl 1.81->1.70; okt-nov og eftir 15.nov betra a ollum spalengdum.
        Hefdi takmarkad villuna 14.nov (+3.4° thegar oll likon syndu frost).
        + FOLSKAR VIDVARANIR: krufning a skyjum leyfir nu 8 %-stiga mun
        (EMA-thjalfun milli utgafu og stadfestingar faerir blonduna um allt
        ad ~6 stig), og thrihyrningsvorn sleppir vindatt (hringmedaltal
        hlytur ekki thrihyrningsojofnunni thegar likon dreifast).
  v9.7  DAGUR 3, 4 OG 5 (sja einnig nedar): spalengdir 72, 96 og 120 klst
        baetast vid (LEAD_BUCKETS). Spar a theim lengdum eru nu geymdar,
        stadfestar og laerdar eins og 1-48 klst: vaegi likana, leidretting
        hvers likans, restleidretting og adstaedaleidretting. Hragagnasafn
        15.-30.nov syndi ad likonin verda aeth kaldari med spalengd (dagur 3
        -1.2°, dagur 5 -1.8°) og Jolly erfdi thad thvi allt umfram 48 klst
        notadi 48-klst laerdominn. NYTT HOLF ER EKKI NOTAD fyrr en thad hefur
        LONG_LEAD_MIN_N stadfest por (~2 vikur); thangad til notar spain
        48-klst laerdominn eins og adur.
        BAKPROF a hragagnasafni 15.-30.nov: leidretting hita a dag 3-5 BAETTI
        EKKI (skekkjan fylgir vedrinu, ekki fostu mynstri) -> LONG_BUCKETS_USE
        = False: hiti/vaegi safna adeins gognum, endurmetid um aramot.
        VINDUR var hins vegar alltaf of haegur (blondun 9 likana sletter ut)
        -> VINDLEIDRETTING DAGS 3-5 med minnkandi upplausn: dagur 3 hver klst
        (+-1 klst), dagur 4 3-klst bil, dagur 5 4 timabil. Laerd i opinni
        lykkju ur hragagnasafni (vindur FYRIR leidrettingu, 14 dagar),
        adeins hlidrun (engin thjoppun), hamark 3 m/s. Bakprof: dagur 3
        1.72->1.68, dagur 4 2.08->1.91, dagur 5 2.47->2.32 m/s.
        OFGAMERKI: ef >= 2 af 9 spam syna hvassvidri/hvidur/mikla urkomu/
        mikinn kulda a einhverjum degi -> fcast["extremes"], tho blandan syni
        minna. Spain naer nu ut dag 5 (til midnaettis).
"""


# ═══════════════════════════════════════════════════════════════════════
#  EFNISYFIRLIT - leitadu ad [TAGGI] til ad stokkva beint a kafla
#
#  Daemi: skrifadu [SKY] i leit og thu ferd beint i skyjahlutann.
#  Sama gildir thegar thu segir Claude "farðu í [SPA]".
#
#    [STADUR]         STADSETNING OG GRUNNSTILLINGAR
#    [GJAFAR]         GJAFAR OG LIKON
#    [STILLINGAR]     STILLIFASTAR - THYNGDIR, THROSKULDAR, ROFAR
#    [VOKTUN]         SJALFSVOKTUN
#    [VERKFAERI]      ALMENN VERKFAERI
#    [TAKN]           TAKN OG LYSINGAR
#    [BIAS]           BIAS-LEIDRETTING (hiti / vindur / att)
#    [URKOMA]         URKOMA
#    [SKY]            SKYJAHULA
#    [MAELING]        RAUNMAELINGAR - METAR OG VEDUR.IS
#    [SOKN]           GAGNASOKN FRA GJOFUM
#    [SAFN]           SPASAFN - GEYMSLA TIL STADFESTINGAR
#    [LIKAN]          LIKANSKRAIN - UPPBYGGING, HLEDSLA, HREINSANIR
#    [REITIR]         REITIR - VINDATT x DAGUR/NOTT x THRYSTITHROUN
#    [LANGTIMASAFN]   LANGTIMASAFN (CSV)
#    [SANNLEIKUR]     SANNLEIKSMAELIR
#    [STADFESTING]    STADFESTING OG NAM  <-- STAERSTI KAFLINN
#    [SPA]            SPAGERD  <-- HER VERDUR SPAIN TIL
#    [YFIRLIT]        YFIRLIT I LOGG
#    [KEYRSLA]        VISTUN OG KEYRSLA
#
# ═══════════════════════════════════════════════════════════════════════

# ═══════════════════════════════════════════════════════════════════════
#  JOLLY UTGAFA - eina talan sem skiptir mali. Skraarnafnid (jolly_v19)
#  er bara vinnuheiti; ÞETTA er raunveruleg utgafa kodans.
# ═══════════════════════════════════════════════════════════════════════
JOLLY_VERSION = "9.7"

import json, math, re, sys
import urllib.request, urllib.error
from datetime import datetime, timezone, timedelta
from pathlib import Path
import xml.etree.ElementTree as ET
from collections import Counter

# --- STILLINGAR ------------------------------------------------------------
LAT, LON   = 65.2620, -14.4035
# ═══════════════════════════════════════════════════════════════════════
#  [STADUR]  STADSETNING OG GRUNNSTILLINGAR
#  Hnit, stodvarnumer, moppur. Breyta HER til ad faera Jolly a annan stad.
# ═══════════════════════════════════════════════════════════════════════

STATION_ID = 571
ICAO       = "BIEG"
DATA_DIR   = Path("docs/data")
DATA_DIR.mkdir(exist_ok=True, parents=True)

OBS_HISTORY_HOURS = 720     # 30 dagar - VINNUSETT til samsvorunar
# 72 klst i stad 12: their ver okkur ef Actions liggur nidri i nokkra daga.
# Med 12 klst var hver ostadfest spa horfin ad eilifu eftir halfan dag.
ARCHIVE_KEEP_PAST = 72

# --- LANGTIMAGAGNASAFN ---------------------------------------------------
# Stadfest por eru skrifud i manadarskiptar CSV-skrar sem eru ALDREI
# hreinsadar. Thetta er thjalfunargagnasettid sjalft - forsenda fyrir
# arstidaskilyrdingu sidar (sunnanatt i januar hegdar ser allt annad en
# sunnanatt i juli). Bias-talan ein getur ekki greint thau, og skilyrding
# tharf 2+ ar til ad hafa nog tilvik i hverjum reit.
#
# Manadarskrar i stad einnar: adeins skra thessa manadar breytist i hverri
# keyrslu, svo git-vidbaeturnar eru smaar og eldri manudir frjosa.
VERIFY_DIR = DATA_DIR / "verify"
ATT_MIN_WS = 2.0   # [v7.2] vindatt adeins sannreynd/laerd vid maeldan vind >= 2 m/s
ATT_SPEED_MIN = 0.3 # [v7.5] lagmarksvaegi likans i attarblondu (m/s) - logn fær litid vaegi
OBS_WAIT_HOURS = 3 # [v7.3] bida svo lengi eftir nakvaemri maelingu stodvar 4271
VERIFY_COLS = ["valid_time", "lead", "src", "month", "hour",
               "wd_ob", "ws_ob",
               "t_fc", "t_ob", "w_fc", "w_ob",
               "d_fc", "d_ob", "p_fc", "p_ob", "c_fc", "c_ob",
               # [v6.9] skýjalög (spá) og METAR-samhengi (mæling)
               "cl_fc", "cm_fc", "ch_fc", "cb_ob", "auto_ob", "ncd_ob",
               # [v7.0] vindkvida: spa og maeling (stod 4271, fg)
               "g_fc", "g_ob",
               # [v7.1] thrystingur: spa (sjavarmal/yfirbord), maeling, throun
               "pm_fc", "ps_fc", "pr_ob", "dp_fc", "dp_ob",
               # [v8.4] raki, urkomugerd og arstid
               "td_fc", "td_ob", "rh_fc", "rh_ob", "tw_ob", "pt_fc", "pt_ob",
               "season",
               # [v8.6] hnjukatheysvisar (spad): 850 hPa vindur/hiti, thrystimunur
               "ws850_fc", "wd850_fc", "t850_fc", "dpk_fc"]

def season_of(month):
    """[v8.4] Vedurfraedilegar arstidir."""
    return {12: "vetur", 1: "vetur", 2: "vetur", 3: "vor", 4: "vor", 5: "vor",
            6: "sumar", 7: "sumar", 8: "sumar"}.get(int(month), "haust")
ARCHIVE_HORIZON   = 120     # [v9.7] var 48 - geyma spar ut dag 5 til stadfestingar
LEAD_BUCKETS      = [1, 3, 6, 12, 24, 48, 72, 96, 120]   # [v9.7] +dagur 3/4/5
LONG_BUCKETS      = (72, 96, 120)  # [v9.7] notud fyrst thegar nog er laert
LONG_LEAD_MIN_N   = 300            # [v9.7] stadfest por (midgildi gjafa) adur en holf er notad
LONG_BUCKETS_USE  = False          # [v9.7] bakprof: hiti-leidretting dag 3-5 hjalpadi ekki enn
DAYC_WIND_ON  = True               # [v9.7] vindleidretting dags 3-5 (opin lykkja)
DAYC_DAYS     = 14                 # gluggi (dagar) ur hragagnasafni
DAYC_K        = 30                 # minnkun: c = summa / (n + K)
DAYC_MIN      = 30                 # lagmarksfjoldi para i bili
DAYC_CAP      = 3.0                # m/s hamark leidrettingar
# [v9.7] OFGAMERKI - eigin vidmid (Vedurstofan gefur ekki fost tolugildi,
# vidvaranir hennar eru ahrifamiðadar). Merki ef >= EXT_MIN_SRC spar syna:
EXT_MIN_SRC   = 2
EXT_WIND      = 15.0               # m/s medalvindur (hvassvidri)
EXT_GUST      = 25.0               # m/s hvidur
EXT_PRECIP    = 15.0               # mm a solarhring
EXT_COLD      = -15.0              # °C
LR                = 0.12    # grunn-laerdomshraedi
LR_MAX            = 0.45    # thak thegar skekkjan er kerfisbundin
LR_RUN_GAIN       = 0.50    # hversu hratt LR vex per samfellt formerki

def adaptive_lr(model, key, err):
    """
    Haekkar laerdomshradann thegar skekkjan hefur SAMA FORMERKI margar
    keyrslur i rod - tha er hun kerfisbundin (nytt vedurkerfi) en ekki sud.
    Fast LR=0.12 tekur ~14 klst ad na ser eftir kerfisskipti; adlagandi
    tekur ~7 klst og gefur um 8% laegra MAE i heild.
    """
    st = model.setdefault("lr_state", {}).setdefault(key, {"run": 0, "last": 0.0})
    if err * st["last"] > 0:
        st["run"] = min(8, st["run"] + 1)
    else:
        st["run"] = 0
    st["last"] = err
    return min(LR_MAX, LR * (1.0 + LR_RUN_GAIN * st["run"]))

# Likon sott gegnum Open-Meteo
# ═══════════════════════════════════════════════════════════════════════
#  [GJAFAR]  GJAFAR OG LIKON
#  Hvada spalikon vid sakjum og hvad thau heita innanhuss.
# ═══════════════════════════════════════════════════════════════════════

MODELS = {
    # UWC-West HARMONIE AROME - sama kerfi sem Vedurstofan notar, 2 km
    "dmi":   "dmi_seamless",
    "knmi":  "knmi_seamless",
    # Hnattlikon
    "ecmwf": "ecmwf_ifs025",
    "icon":  "icon_seamless",
    "ukmo":  "ukmo_seamless",
    "mfr":   "meteofrance_seamless",
    "gfs":   "gfs_seamless",
}

# Gjafar med eigin API - hver med sina fetch-adferd
EXTRA_KEYS = ["harmonie", "metno"]
ALL_KEYS   = list(MODELS.keys()) + EXTRA_KEYS

# Jolly sjalf er stadfest eins og hver annar gjafi, en hun fer ALDREI
# i thyngdarutdeilingu ne bias-leidrettingu - hun ER nidurstadan.
# An thessa hofum vid engan malikvarda a hvort Jolly se betri en
# besta einstaka likanid.
JOLLY_KEY   = "jolly"
VERIFY_KEYS = ALL_KEYS + [JOLLY_KEY]

# Skyjahula: lagmarksfjoldi i hverjum flokki adur en flokkabundin
# leidretting er notud i stad flatrar
MIN_CLOUD_N = 6

# --- THYNGDIR ERU SER FYRIR HVERJA BREYTU --------------------------------
# GFS getur verid lelegt i hita en gott i vindi. Ad nota hitaskekkju til ad
# vega vindspa er villa - hver breyta faer sina eigin rodun.
# ═══════════════════════════════════════════════════════════════════════
#  [STILLINGAR]  STILLIFASTAR - THYNGDIR, THROSKULDAR, ROFAR
#  Allt sem vid fikrum i thegar vid stillum. Nam, foll og throskuldar.
# ═══════════════════════════════════════════════════════════════════════

WEIGHT_VARS = ["hiti", "vindur", "att", "urkoma", "sky"]

# EPS ver okkur gegn 1/MAE -> uendanlegt og VERDUR ad passa vid kvarda
# breytunnar: hiti/vindur i einingum ~1, urkoma i mm ~0.1, sky i % ~10.
EPS_BY_VAR = {"hiti": 0.05, "vindur": 0.05, "att": 3.0,
              "urkoma": 0.02, "sky": 2.0}

# Urkoma er strjal (mest nullur) svo hun tharf fleiri samanburdi
# adur en rodun er marktaek.
MIN_N_BY_VAR = {"hiti": 4, "vindur": 4, "att": 6, "urkoma": 12, "sky": 6}

# --- FALL-EINKUNN: likan sem er OREGLULEGA skakkt faer 0 vaegi ------------
# [MIKILVAEGT] Vid maelum a MAE EFTIR bias-leidrettingu, ekki hrau MAE.
# Likan sem er STODUGT skakkt i somu att (t.d. alltaf +20% sky) er
# VERDMAETT - bias lagar thad fullkomlega. Thad sem vid viljum fella ut er
# likan sem er OREGLULEGT: haavadi sem enginn bias getur lagad.
#
# Fallid er AFTURKRAEFT: likanid er maelt afram og kemst sjalfkrafa inn
# aftur eftir RECOVER_N samfelldar godar spar. Vid geymum ALDREI ut gogn.
# Throskuldar stilltir a RAUNGOGNUM (16.ag): 2.8x a skyi fellir 3 verstu
# (dmi/ukmo/knmi) en heldur 6 likonum - nog fjolbreytni. Haerri throskuldur
# a hita/vindi thvi thar eru likonin thett saman og fall vaeri of hart.
# [v7.7] VAEGISPROF (endurspilun, 32.000 por): ad henda likani alveg ut
# skadar (besta likanid eitt var ALLTAF verst; skyjathyngdir hrundu i 3 likon
# og Jolly vard verri en jafnt medaltal). Likon fa litid vaegi, aldrei null.
MODEL_DROP_ENABLED = False
# Skarpt vaegi fyrir hita: thyngd^5 (~ 1/MAE^5). Hiti @6klst 1.20 -> 1.07,
# @24klst 1.32 -> 1.19 (sidustu vikur); vindur/sky: engin bót, haldast mild.
WEIGHT_POWER = {"hiti": 5.0}
FAIL_RATIO   = {"hiti": 3.5, "vindur": 3.5, "att": 3.0,
                "urkoma": 4.0, "sky": 2.8}   # x MAE besta likans

# --- RESTLEIDRETTING: TILRAUN v3.8 --------------------------------------
# Medlimir eru THEGAR bias-leidrettir adur en their blandast. Ef su
# leidretting virkar aetti restbias ad falla i kringum null. Hun gerir thad
# EKKI - hun rennur i thakid (sky -12.0, att -10.2) og situr thar. Thad
# bendir til ad hun se ekki ad leidretta kerfisbundna skekkju heldur ad
# ELTA HAVADA - hun fittar sig ad sidustu maelingum.
#
# Sonnun: Jolly hiti @6klst = 1.10 en MEDALTAL medlima = 0.81. Vegin
# blanda a ALLTAF ad vera betri en medaltal hlutanna. Ad vera verri thydir
# ad eitthvad er lagt vid EFTIR blondun sem eydileggur hana.
#
# Med False laerum vid restbias afram (thad segir okkur hver raunveruleg
# eftirstandandi skekkja er) en BEITUM henni EKKI a spana.
# --- RESTLEIDRETTING: v4.7 - KVEIKT A HITA, SLOKKT A HINUM ---------------
# Fjogurra daga tilraun (slokkt a ollu) syndi:
#   - vindur/att/sky: Jolly batnadi an leidrettingar -> ENN slokkt
#   - hiti: restbias SAT FAST A THAKINU (-1.50) dag eftir dag. Thad thydir
#     hun sa VIDVARANDI hlyhlutdraegni sem vid vorum ekki ad leidretta -
#     og 21.ag STADFESTIST thad: Jolly +5.1° of hly thegar utgeislunar-
#     kolnun i logni/heidskiru kvoldi let hitann falla hratt en modelin
#     (og thvi Jolly-blandan) elta ekki. Kveikt a hita, thak RYMKAD ur
#     1.5 i 4.0 thvi 1.5 dugdi audsjaanlega ekki vid theim adstaedum.
# [v6.5] HITI SLOKKT - SANNAD MED ENDURSPILUN (backtest.py) a 26.586 porum.
# Restbias a hitablondu gerir spana VERRI a naestum ollum spalengdum, med
# ollum gluggum (2/7/14 dagar), og thvi styttri gluggi thvi verra: hitaskekkja
# her er vedurlagshad, ekki kerfisbundin, svo leidrettingin eltir gaerdaginn.
# Allt timabilid @24klst: hratt medaltal 1.26 | +restbias(14d) 1.32 | (2d) 1.41.
# Restbias Jolly (LR 0.12 a klst) samsvarar STUTTUM glugga = versti flokkurinn.
APPLY_JOLLY_RESIDUAL = {"hiti": False, "vindur": False,
                        "att": False, "sky": False}

# Thok a restleidrettingu. Voru adur hardkodud inni i lykkjunni svo
# sjalfsvoktunin gat ekki vitad hver thau eru - thad olli NameError og
# felldi keyrsluna. Nu ein uppspretta sem baedi namid og voktunin nota.
JOLLY_BIAS_CAP = {"hiti": 4.0, "vindur": 1.5, "att": 12.0, "sky": 12.0}

# [v6.1] ORYGGISNET A member_bias (cond_bias_value). Rannsokn a vindi
# stadfesti ad SKILYRT VINDBIAS (+1.3 til +2.4 i N-dagur) er STÖÐUGT
# milli spalengda og LIKLEGA RAUNVERULEGT (dalvindshrödun sem grofgerd
# likon na ekki - allir 9 gjafar syna SAMA teikn, svipud staerd). EKKI
# villa i dag. EN cond_bias_value hefur ALDREI haft NOKKURT thak - ef
# fair punktar i reit fa storar utlagaskekkjur eiga their engan CAP eins
# og restbias (JOLLY_BIAS_CAP) hefur haft sidan v3.4. Settum thvi somu
# vorn a, med thaki HÆRRA en NUVERANDI stærstu gildi (svo engin breyting
# a hegdun i dag) - eingongu vörn gegn framtíðar utlogum.
MEMBER_BIAS_CAP = {"hiti": 5.0, "vindur": 4.0, "att": 30.0, "sky": 30.0}

# --- MEDLIMA-BIAS: TILRAUN v4.0 -----------------------------------------
# Sannleiksmaelirinn (19.ag) syndi ad ALMENNA hita-biasid gerir 8 af 9
# likonum VERRI: medaltal 1.52 -> 1.72 (+13%). Adeins harmonie batnar -
# og thad er eina likanid med naestum null skilyrt bias.
#
# Med False fyrir breytu er EKKERT bias lagt a medlimi i theirri breytu
# (hvorki almennt ne skilyrt). Vid maelum svo hvort Jolly batni.
#
# [v5.6] SPALENGDAR-MEÐVITAД TILRAUN A HITA: akvordunin um ad slokkva
# a hita-bias (19.ag) var byggd EINGONGU a sannleiksmaelinum sem maelir
# ADEINS @1klst. Ohaefilegt ad lata thad gilda um allar sex spalengdir -
# vid 24-48klst hafa medlimir haft miklu lengri tima til ad reka fra
# upphafsastandi, svo kerfisbundin skekkja (sem member_bias er hannad
# til ad leidretta) gaeti verid RAÐANDI hluti af skekkjunni thar, ólíkt
# vid 1klst thar sem hun bætti vid suð.
#
# Gildi geta nu verid:
#   True / False  - eins og adur, gildir a ollum spalengdum
#   set af strengjum - t.d. {"24","48"} - AÐEINS virkt vid thaer spalengdir
#
# [v5.9] AFTURKOLLUN A v5.6-TILRAUN. Notandi tok eftir ALVARLEGRI
# afturfor i 24-48klst nakvaemni og bad um endurskodun. v5.6-tilraunin
# (hiti kveikt vid 24/48klst) var EINA breytingin i thessu ferli sem var
# ALDREI MAELD BEINT - eingongu rokstudd. Grunur: TVOFOLD LEIDRETTING -
# restbias (jolly_bias) laerdi sina -1 til -2° leidrettingu A MEDAN
# member_bias var SLOKKT, og lærir HAEGT (lagt LR). Thegar member_bias
# kviknadi vid 24/48klst i v5.6 fjarlaegdi hann HLUTA af upprunalegu
# skekkjunni ur HVERJUM medlim ADUR EN blondun - en restbias VISSI EKKI
# AF THVI og helt afram ad beita SAMA STORA leidrettingu sem miðadist
# vid GOMLU (staerri) skekkjuna. Netto: oleidrett um allt ad 1-2° i
# ranga att. Sama EÐLI og tvöfalda leidrettingin i agust (v3.4) - tvaer
# ohaðar leidrettingar, laerdar a olikum tima, sem vita ekki hvor af
# annarri. AFTURKALLAD i thekkt, MAELT ASTAND fra 19.agust.
#
# [v6.3] ENDURTEKID VID 24/48KLST - i thetta sinn RETT. Sky og att bata
# bædi verulega (-100%->-2/-7%, -100%->-22/-10%) eftir ad hafa fengid
# BAEDI login (skilyrt bias OG restleidretting). Hiti er nu EINA breytan
# an skilyrts bias - SKILYRT HITABIAS taflan hefur reiknad gognin allan
# timann, an thess ad theim se nokkru sinni beitt. Sama strukturlega
# handicap og sky hafdi (vantar eitt lag), liklega skyring a thvi ad
# hiti er nu eina breytan enn föst i -100% vid 24/48klst.
#
# LYKILMUNUR FRA v5.6-TILRAUNINNI: tha var kveikt her ADEINS - restbias
# hafdi thegar laert i marga daga UNDIR "engin skilyrt leidretting"
# astandi, svo hun helt afram ad beita STORRI leidrettingu sem miðadist
# vid odaerdrettar spar, OFAN A nyju skilyrtu leidretinguna - tvöfeldun.
# Nu er NULLSTILLING A jolly_bias(hiti) VID 24/48KLST GERD i SOMU utgafu
# (sja hreinsunarblokk nedar, v63_hiti_2448_reset) svo ekkert bil myndast
# thar sem tvaer leidrettingar geta stangast a.
# [v6.5] HITI SLOKKT ALLS STADAR - endurspilun synir ad bias-leidretting
# medlima i hita gerir blonduna VERRI yfir allt timabilid a ollum
# spalengdum (medaltal leidrett 1.25-1.42 a moti hratt 1.20-1.38). Stadfestir
# sannleiksmaelinn 19.ag. v6.3-tilraunin (24/48klst) afturkollud.
# [v7.4] VINDUR SLOKKT - endurspilun (sept): leidretting eftir vindatt x
# dag/nott hjalpar 0.03-0.07 m/s yfir allt timabilid en SKADAR jafn mikid
# sidustu 2 vikur - ostodug. Birt Jolly var VERST allra adferda vid 6-48 klst.
# [v7.5] ATT SLOKKT - endurspilun (vindur >= 2 m/s): leidretting per likan
# ostodug (hjalpar sidustu vikur, skadar yfir allt timabilid).
APPLY_MEMBER_BIAS = {"hiti": False, "vindur": False, "att": False,
                     "urkoma": False, "sky": True}   # [v7.6] urkoma slokkt

def _member_bias_on(var, bs):
    """Er member_bias virk fyrir thessa breytu VID THESSA spalengd."""
    v = APPLY_MEMBER_BIAS.get(var, True)
    if isinstance(v, (set, frozenset, list, tuple)):
        return str(bs) in v
    return bool(v)

# --- SKILYRTAR THYNGDIR -------------------------------------------------
# Ekki bara "hver er bestur i hita" heldur "hver er bestur i hita I
# NORDANATT AD NOTTU". Likan sem er frabaert i sudlaegri att getur verid
# onytt i nordanatt - medaltal fela thad.
#
# Shrinkage: thunnur reitur fellur aftur a almennu thyngdirnar svo vid
# laerum ekki havada. Vid fullt traust tharf CELLW_FULL_N por.
CELLW_MIN_N   = 12     # undir thessu: nota EINGONGU almennar thyngdir
CELLW_FULL_N  = 60     # yfir thessu: nota EINGONGU reit-thyngdir
CELLW_LR      = 0.10   # veldisjofnun a reit-MAE

# [v5.6] SER KURFA FYRIR SKILYRTAR THYNGDIR - ekki sama og COND_LEAD_TRUST.
# v5.5 endurnytti COND_LEAD_TRUST (buin til fyrir skilyrt BIAS) beint fyrir
# THYNGDIR. Threar keyrslur af gognum (28.-29.ag) synda STOÐUGT mynstur:
# 24klst BATNADI throung og thett (3.08->2.77->2.54) en 48klst VERSNADI
# throung og thett (2.77->2.94->3.01). Likleg skyring: 0.2 vid 48klst er
# OF LAGT - kerfid fellur nær eingongu a almennu thyngdirnar thar sem
# reit-thyngdir gaetu i raun hjalpad, ekki bara skadad.
#
# THETTA ER TILRAUN, ekki endanlegt svar - fylgjumst afram med gognum.
CELLW_LEAD_TRUST = {"1": 1.00, "3": 1.00, "6": 0.90,
                     "12": 0.65, "24": 0.55, "48": 0.45}

def cell_weight_blend(n, bs=None):
    """
    Hlutfall reit-thyngda a moti almennum. 0 = almennar, 1 = reitur.

    [v5.5] SPALENGDAR-MEÐVITAД. Reiturinn er valinn ur SPADRI vindatt
    (grov_att), og su spa verdur ovissari eftir thvi sem lengra er spad.

    [v5.6] Notar NU CELLW_LEAD_TRUST i stad COND_LEAD_TRUST - saerhaefd
    kurfa fyrir thyngdir, thar sem gogn syndu ad bias-kurfan (0.2 vid
    48klst) var of ihaldssom fyrir thyngdir sérstaklega.
    """
    base = 0.0
    if n <= CELLW_MIN_N:  base = 0.0
    elif n >= CELLW_FULL_N: base = 1.0
    else: base = (n - CELLW_MIN_N) / float(CELLW_FULL_N - CELLW_MIN_N)
    if bs is None:
        return base
    return base * CELLW_LEAD_TRUST.get(bs, 0.5)

# ══════════════════════════════════════════════════════════════════════
#  SJALFSVOKTUN
#
#  Jolly keyrir 24x a dag en vid litum a hana stopult. Villur sem koma
#  upp kl 3 um nott hafa adur legid odagreindar i marga daga - tvofalda
#  leidrettingin, 24-klst gamli METAR, tapadar keyrslur.
#
#  Her safnar hun vidvorunum i gegnum keyrsluna og prentar STODU-blokk
#  EFST i loggnum. Ein lina til ad lita a: "OK" eda listi af thvi sem
#  tharf ad skoda. Hun man lika sidustu keyrslur (health.json) svo hun
#  geti greint THROUN - t.d. restbias sem vex jafnt og thett.
# ══════════════════════════════════════════════════════════════════════
# ═══════════════════════════════════════════════════════════════════════
#  [VOKTUN]  SJALFSVOKTUN
#  Vidvaranir, STODU-blokk, souguminni milli keyrslna (health.json).
# ═══════════════════════════════════════════════════════════════════════

_HEALTH = []          # vidvaranir thessarar keyrslu

def warn(msg, alvarlegt=False):
    """Skrair vidvorun sem birtist efst i loggnum."""
    _HEALTH.append(("!!" if alvarlegt else " *", msg))

def health_history(cur):
    """
    Vistar lykiltolur og ber saman vid fyrri keyrslur.
    Skilar lista af throunar-vidvorunum.
    """
    path = DATA_DIR / "health.json"
    st = load_json(path, {"runs": []})
    out = []
    prev = st.get("runs", [])

    # Restbias sem VEX jafnt og thett er merki um jakvaeda afturvirkni -
    # nakvaemlega thad sem tvofalda leidrettingin olli. Grip thad snemma.
    for var in ("hiti", "vindur", "att", "sky"):
        if not APPLY_JOLLY_RESIDUAL.get(var):   # [v7.4] ovirk = engin ahrif a spa
            continue
        seq = [r.get("rb", {}).get(var) for r in prev[-3:]]
        seq = [abs(x) for x in seq if x is not None]
        now_v = abs(cur.get("rb", {}).get(var) or 0.0)
        if len(seq) >= 3 and now_v > 0.05:
            if all(seq[i] < seq[i+1] for i in range(len(seq)-1)) and now_v > seq[-1]:
                out.append(f"restbias {var} VEX jafnt og thett "
                           f"({' -> '.join(f'{x:.2f}' for x in seq)} -> {now_v:.2f})")

    # Engin ny por lengi = kerfid laerir ekki
    no_new = 0
    for r in reversed(prev):
        if r.get("np", 0) > 0: break
        no_new += 1
    if cur.get("np", 0) == 0 and no_new >= 6:
        out.append(f"engin ny por i {no_new+1} keyrslur - laerir ekki")

    st["runs"] = (prev + [cur])[-40:]
    save_json(path, st)
    return out

def health_block():
    """STODU-blokkin sem fer EFST i loggnum."""
    if not _HEALTH:
        return "STADA  OK - ekkert athugavert\n"
    alv = sum(1 for t, _ in _HEALTH if t == "!!")
    hdr = (f"STADA  {len(_HEALTH)} ATRIDI"
           + (f" ({alv} ALVARLEG)" if alv else "") + ":")
    lines = [hdr] + [f"  {t} {m}" for t, m in _HEALTH]
    return "\n".join(lines) + "\n"

def corrected_member(model, m, bs, cell, var, raw):
    """
    NAKVAEMLEGA sama leidretting og spain notar - fyrir hverja breytu.

    [MIKILVAEGT] Sky fer EKKI i gegnum einfalda samlagningu heldur
    correct_cloud() sem er flokkabundid OG klemmir i 0-100. Adur notudu
    sannleiksmaelirinn og krufningin einfalda samlagningu og fengu tha
    NEIKVAEDA skyjahulu (-34.8%) sem er edlisfraedilega omoguleg. Thad
    var gervi i maelitaekinu, ekki villa i spanni - en thad let
    thrihyrningsvornina hropa ad osekju.

    Vindur er klemmdur vid 0 og att vafid i 0-360, eins og i spanni.
    """
    if raw is None:
        return None
    if var == "sky":
        return correct_cloud(raw, model, m, bs)
    gen = ((model.get("bias", {}).get(m, {}) or {})
           .get(bs) or {}).get(var, 0.0) or 0.0
    b = member_bias(model, m, bs, cell, var, gen)
    if var == "att":
        return wrap360(raw + b)
    if var == "vindur":
        return max(0.0, raw + b)
    return raw + b

def member_bias(model, m, bs, cell, var, general):
    """
    Bias sem er raunverulega lagt a medlim. Ein leid inn - svo
    sannleiksmaelirinn geti notad NAKVAEMLEGA sama utreikning og spain.
    """
    if not _member_bias_on(var, bs):
        return 0.0
    return cond_bias_value(model, m, bs, cell, var, general)
FAIL_MIN_N   = 10      # ekki fella ut fyrr en nogu morg por
RECOVER_N    = 3       # samfelldar godar spar til ad koma aftur inn
RECOVER_TOL  = 1.5     # "god spa" = innan 1.5x af besta thann tima

# Undir thessu er MAE svo lag ad hlutfallsbati er merkingarlaus
# (samsvarar um thad bil maelinakvaemni stodvarinnar)
SKILL_FLOOR = {"hiti": 0.15, "vindur": 0.20, "att": 5.0,
               "urkoma": 0.05, "sky": 3.0}

# --- MET Norway (api.met.no) --------------------------------------------
# Skilmalar krefjast einkennandi User-Agent med tengilid. Almennur eda
# vantandi UA gefur 403 Forbidden - ekki haegingu. Hnit mest 4 aukastafir.
METNO_UA  = ("Jolly-Weather/2.1 "
             "(+https://github.com/Blodnasir10/jolly-weather)")
METNO_URL = ("https://api.met.no/weatherapi/locationforecast/2.0/complete"
             f"?lat={LAT:.4f}&lon={LON:.4f}&altitude=23")   # BIEG er i 23 m

# HARMONIE-kerfid er a 2 km yfir Island, hnattlikonin a 9-25 km
# Bonus SER FYRIR HVERJA BREYTU. Uppl0usnarforskotid a 2 km gildir fyrir
# hita og vind - en HARMONIE-skyjahulan er ekki maeling heldur thydd ur
# islenskum vedurtexta ("skyjad" -> 70%), svo hun faer engan bonus.
# Sama gildir um vindatt sem kemur sem bokstafir (22.5 grada upplausn).
MODEL_BONUS = {
    "hiti":   {"harmonie": 1.20, "dmi": 1.15, "knmi": 1.10},
    "vindur": {"harmonie": 1.15, "dmi": 1.15, "knmi": 1.10},
    "urkoma": {"harmonie": 1.10, "dmi": 1.15, "knmi": 1.10},
    "sky":    {"dmi": 1.15, "knmi": 1.10},     # harmonie: texti, enginn bonus
    # HARMONIE-attin kemur sem bokstafir (22.5 gr upplausn) - enginn bonus
    "att":    {"dmi": 1.15, "knmi": 1.10},
}

HOURLY_VARS = ",".join([
    "temperature_2m", "dew_point_2m", "relative_humidity_2m",
    "windspeed_10m", "winddirection_10m", "windgusts_10m",
    "precipitation", "weathercode",
    "cloud_cover", "cloud_cover_low", "cloud_cover_mid", "cloud_cover_high",
    "visibility", "cape", "is_day",
    "surface_pressure",          # fyrir thrystiþroun (urkomuskilyrding)
    "pressure_msl",              # [v7.1] sjavarmalsthrystingur - sambaerilegur milli likana
])

def mean_series(fc, key):
    """[v7.1] Medaltal likana fyrir breytu, per timapunkt. Lyklar Open-Meteo
    heita t.d. 'pressure_msl_ecmwf' thegar morg likon eru sott - adur var
    leitad ad 'surface_pressure' an vidskeytis, sem var ALDREI til:
    thrystithroun var tom i 100% faerslna."""
    H = fc.get("hourly", {}); out = []
    for i in range(len(H.get("time", []))):
        v = []
        for api in MODELS.values():
            a = H.get(f"{key}_{api}", [])
            if i < len(a) and a[i] is not None: v.append(a[i])
        if not v:
            a = H.get(key, [])
            if i < len(a) and a[i] is not None: v.append(a[i])
        out.append(sum(v) / len(v) if v else None)
    return out

# --- LOGGUN ----------------------------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [VERKFAERI]  ALMENN VERKFAERI
#  Netkoll, skraarvinnsla, stardfraedi, hringlaga reikningur, timastimplar.
# ═══════════════════════════════════════════════════════════════════════

class Tee:
    """
    Prentar a stdout (svo Actions sjai thad) OG safnar i minni,
    svo loggin se vistud i repoinu. Actions eydir loggum eftir 90 dogum -
    thessi lifir jafn lengi sem repoid.
    """
    def __init__(self):
        self.lines = []

    def write(self, txt):
        sys.__stdout__.write(txt)
        self.lines.append(txt)

    def flush(self):
        sys.__stdout__.flush()

    def text(self):
        return "".join(self.lines)


# --- HJALPARFOLL -----------------------------------------------------------
def fetch_url(url, as_text=False, timeout=30, headers=None, with_meta=False):
    """
    Saekir slod. Med with_meta=True skilar (gogn, svarhofud) i stad gagna,
    og skilar (None, {"status": 304}) ef efnid hefur ekki breyst.
    """
    hdr = {"User-Agent": "Jolly-Weather/2.1"}
    if headers: hdr.update(headers)
    req = urllib.request.Request(url, headers=hdr)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:  # noqa
            raw = r.read().decode("utf-8", errors="replace")
            data = raw if as_text else json.loads(raw)
            if with_meta:
                return data, {"status": r.status,
                              "last_modified": r.headers.get("Last-Modified"),
                              "expires": r.headers.get("Expires")}
            return data
    except urllib.error.HTTPError as e:
        if e.code == 304 and with_meta:
            return None, {"status": 304}
        raise

def load_json(path, default):
    if not path.exists():
        return default
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return default

# [v9.3] HRAGAGNASAFN - sja utgafusogu
ARCHIVE_RAW_ON  = True
ARCHIVE_RAW_DIR = Path("archive")
_LAYER_LOG = []          # eitt dict per spaklukkustund, fyllt i make_forecast
OM_FALLBACK = None       # [v9.5] {"from": keyrsla, "age_h": klst} ef varaleid notud
OM_FALLBACK_MAX_AGE_H = 12
OM_RETRY_WAITS = [30, 60, 120, 240, 270]   # sek a milli tilrauna (~12 min alls)
KRUFNING_TOL = 8.0       # [v9.6] sky, %-stig (var 2.0 - EMA-rek gaf folskar vidvaranir)

def temp_envelope_margin(lead):
    """[v9.6] Hve langt (°C) Jolly ma fara ut fyrir bil likananna.
    None = ekkert net (nowcast a fyrstu klst fylgir maelingu)."""
    if lead < 3:
        return None
    return 1.5 if lead < 6 else 1.0

def om_from_archive(max_age_h=OM_FALLBACK_MAX_AGE_H):
    """[v9.5] Endurbyggir sidasta Open-Meteo svar ur hragagnasafninu.
    Skilar (gogn, aldur_klst, keyrsla) eda (None, None, None)."""
    import gzip
    st = load_json(ARCHIVE_RAW_DIR / "state.json", {})
    if not st.get("om_time"):
        return None, None, None
    cache = {}
    def rec_of(ref):
        if ref not in cache:
            with gzip.open(ARCHIVE_RAW_DIR / ref) as f:
                cache[ref] = json.loads(f.read().decode("utf-8"))
        return cache[ref]
    # Hvenaer naedist sidast i FERSK Open-Meteo gogn? Nyjasta skra sem
    # hefur om_time og er ekki sjalf varaleid.
    files = sorted(ARCHIVE_RAW_DIR.glob("*/*.json.gz"))[-(max_age_h + 3):]
    last_ok = None
    for p in reversed(files):
        try:
            r = rec_of(f"{p.parent.name}/{p.name}")
        except Exception:
            continue
        if r.get("om_fallback"):
            continue
        if "om_time" in (r.get("sources") or {}):
            last_ok = r.get("run"); break
    if not last_ok:
        return None, None, None
    age = (datetime.now(timezone.utc)
           - datetime.strptime(last_ok, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
           ).total_seconds() / 3600.0
    if age > max_age_h:
        print(f"  varaleid: sidustu Open-Meteo gogn {age:.1f} klst gomul - of gomul")
        return None, None, None
    def data_of(key):
        e = st.get(key)
        if not e:
            return None
        return (rec_of(e["f"]).get("sources", {}).get(key) or {}).get("data")
    times = data_of("om_time")
    if not times:
        return None, None, None
    now_h = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:00")
    if now_h not in times:
        print("  varaleid: nuverandi klukkustund er ekki i eldri gognum")
        return None, None, None
    hourly = {"time": times}
    n_ok = 0
    for k, api in MODELS.items():
        dd = data_of(k)
        if not dd:
            continue
        for var, vals in dd.items():
            if isinstance(vals, list) and len(vals) == len(times):
                hourly[f"{var}_{api}"] = vals
        n_ok += 1
    if n_ok < 5:
        return None, None, None
    return {"hourly": hourly}, age, last_ok

def archive_raw(fc, extras, fcast, obs, metar):
    import gzip, hashlib
    now = datetime.now(timezone.utc)
    d = ARCHIVE_RAW_DIR / now.strftime("%Y-%m")
    d.mkdir(parents=True, exist_ok=True)
    name = now.strftime("%dT%H") + ".json.gz"
    ref = f"{d.name}/{name}"
    st_path = ARCHIVE_RAW_DIR / "state.json"
    state = load_json(st_path, {})
    rec = {"run": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "version": JOLLY_VERSION,
           "sources": {}}
    n_new = n_same = 0
    def put(key, payload):
        nonlocal n_new, n_same
        raw = json.dumps(payload, separators=(",", ":"), sort_keys=True, default=str)
        h = hashlib.sha256(raw.encode()).hexdigest()[:16]
        prev = state.get(key)
        if prev and prev.get("h") == h and prev.get("f") != ref:
            rec["sources"][key] = {"same_as": prev["f"]}; n_same += 1
        else:
            rec["sources"][key] = {"data": payload}
            state[key] = {"h": h, "f": ref}; n_new += 1
    if fc and fc.get("hourly"):
        hh = fc["hourly"]
        put("om_time", hh.get("time"))
        for k, api in MODELS.items():
            suf = "_" + api
            put(k, {var[:-len(suf)]: v for var, v in hh.items() if var.endswith(suf)})
    for k, v in (extras or {}).items():
        if v is not None: put(k, v)
    rec["jolly"] = {k: v for k, v in (fcast.get("hourly") or {}).items()
                    if not k.startswith("model_")}
    rec["layers"] = _LAYER_LOG
    rec["obs"] = obs[-6:] if isinstance(obs, list) else None
    rec["metar"] = metar[-6:] if isinstance(metar, list) else None
    rec["foehn"] = globals().get("FOEHN")
    if OM_FALLBACK:
        rec["om_fallback"] = OM_FALLBACK          # [v9.5]
    blob = gzip.compress(json.dumps(rec, separators=(",", ":"), default=str,
                                    ensure_ascii=False).encode("utf-8"), 9)
    with open(d / name, "wb") as f:
        f.write(blob)
    save_json(st_path, state)
    print(f"  HRAGAGNASAFN: {ref} {len(blob) / 1024:.1f} KB "
          f"({n_new} gjafar nyir, {n_same} obreyttir)")

def save_json(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)

def mean(v):
    x = [a for a in v if a is not None]
    return sum(x) / len(x) if x else None

def mae(pairs):
    v = [(a, b) for a, b in pairs if a is not None and b is not None]
    return sum(abs(a - b) for a, b in v) / len(v) if v else None

def bias(pairs):
    """Skilar (spa - maeling). Positift = likanid ofmetur."""
    v = [(a, b) for a, b in pairs if a is not None and b is not None]
    return sum(b - a for a, b in v) / len(v) if v else None

def parse_t(s):
    """'2026-07-23T14:00' -> datetime (UTC)"""
    return datetime.strptime(s, "%Y-%m-%dT%H:00").replace(tzinfo=timezone.utc)

def fmt_t(dt):
    return dt.strftime("%Y-%m-%dT%H:00")

def wrap360(a):
    return a % 360.0

def ang_diff(fc, ob):
    """
    Formerkt hornaskekkja i [-180,180). 350 gr a moti 10 gr = +20, ekki -340.
    Thetta er astaedan fyrir thvi ad vindatt tharf sina eigin reikninga -
    venjulegt frádrag gefur rugl vid nordurpunktinn.
    """
    return ((fc - ob + 180.0) % 360.0) - 180.0

def circ_mae(pairs):
    """MAE fyrir horn - medaltal af algildri hornaskekkju."""
    v = [(o, f) for o, f in pairs if o is not None and f is not None]
    if not v: return None
    return sum(abs(ang_diff(f, o)) for o, f in v) / len(v)

def circ_bias(pairs):
    """
    Kerfisbundid vik i hornum, reiknad sem hringmedaltal af skekkjunni.
    Positift = likanid snyr attinni rangsaelis vid raunveruleikann.
    """
    v = [(o, f) for o, f in pairs if o is not None and f is not None]
    if not v: return None
    errs = [math.radians(ang_diff(f, o)) for o, f in v]
    ss = sum(math.sin(e) for e in errs) / len(errs)
    cs = sum(math.cos(e) for e in errs) / len(errs)
    return math.degrees(math.atan2(ss, cs))

def deg_to_dir(d):
    if d is None: return None
    dirs = ["N","NNA","NA","ANA","A","ASA","SA","SSA",
            "S","SSV","SV","VSV","V","VNV","NV","NNV"]
    return dirs[round(d / 22.5) % 16]

def dir_to_deg(d):
    m = {"N":0,"NNA":22.5,"NA":45,"ANA":67.5,"A":90,"ASA":112.5,"SA":135,
         "SSA":157.5,"S":180,"SSV":202.5,"SV":225,"VSV":247.5,"V":270,
         "VNV":292.5,"NV":315,"NNV":337.5,
         "NNE":22.5,"NE":45,"ENE":67.5,"E":90,"ESE":112.5,"SE":135,
         "SSE":157.5,"SSW":202.5,"SW":225,"WSW":247.5,"W":270,"WNW":292.5,
         "NW":315,"NNW":337.5}
    return m.get(str(d).strip().upper())

def beaufort(ms):
    if ms is None: return None
    lim = [0.5,1.6,3.4,5.5,8.0,10.8,13.9,17.2,20.8,24.5,28.5,32.7]
    for i, l in enumerate(lim):
        if ms < l: return i
    return 12

def lead_interp(h, buckets=None):
    """
    Skilar (nedra_holf, efra_holf, hlutfall) fyrir linulega bruun.
    Bias vex jafnt med spalengd, svo ad nota naesta holf gefur stall:
    spa vid 9 klst notar 6-klst bias en aetti ad vera naer 12-klst.
    Bruun faer ~93% af thvi sem finni holf gefa, an thess ad deila gognum.
    [v9.7] buckets = holf sem ma nota (active_buckets); annars oll.
    """
    BK = list(buckets) if buckets else LEAD_BUCKETS
    if h <= BK[0]:
        return str(BK[0]), str(BK[0]), 0.0
    if h >= BK[-1]:
        return str(BK[-1]), str(BK[-1]), 0.0
    for i in range(len(BK) - 1):
        lo, hi = BK[i], BK[i + 1]
        if lo <= h <= hi:
            f = (h - lo) / (hi - lo)
            return str(lo), str(hi), f
    return str(BK[-1]), str(BK[-1]), 0.0


def blend2(lo_val, hi_val, f, angle=False):
    """Bruar milli tveggja gilda. Horn eru bruud hringlaga."""
    if lo_val is None: return hi_val
    if hi_val is None: return lo_val
    if not angle:
        return lo_val * (1 - f) + hi_val * f
    d = ang_diff(hi_val, lo_val)
    return wrap360(lo_val + d * f)


def lead_bucket(h, buckets=None):
    """Naesta spalengdarhólf fyrir spalengd h (klst).
    [v9.7] buckets = holf sem ma nota (sja active_buckets); annars oll."""
    if h <= 2:    b = 1
    elif h <= 4:  b = 3
    elif h <= 9:  b = 6
    elif h <= 18: b = 12
    elif h <= 36: b = 24
    elif h <= 60: b = 48
    elif h <= 84: b = 72
    elif h <= 108: b = 96
    else:         b = 120
    if buckets and b not in buckets:
        b = max([x for x in buckets if x <= b] or [buckets[0]])
    return b

def active_buckets(model):
    """[v9.7] Holf sem spain ma nota: 1-48 alltaf; 72/96/120 hvert um sig
    thegar midgildi stadfestra para gjafa i lead_mae nær LONG_LEAD_MIN_N
    (og ollum styttri langholfum lika - engin gotun)."""
    out = [b for b in LEAD_BUCKETS if b not in LONG_BUCKETS]
    if not LONG_BUCKETS_USE:
        return out
    lm = (model or {}).get("lead_mae", {}) or {}
    for b in LONG_BUCKETS:
        ns = sorted(v.get("n", 0) for k, v in (lm.get(str(b)) or {}).items()
                    if isinstance(v, dict) and k != JOLLY_KEY)
        if ns and ns[len(ns) // 2] >= LONG_LEAD_MIN_N:
            out.append(b)
        else:
            break
    return out

def day_slot(lead, hour):
    """[v9.7] Bil fyrir vindleidrettingu: dagur 3 = hver klst,
    dagur 4 = 3-klst bil, dagur 5 (og lengra) = 6-klst timabil."""
    if lead <= 72:
        return (3, hour)
    if lead <= 96:
        return (4, hour // 3)
    return (5, hour // 6)

def fit_day_wind(obs):
    """[v9.7] Laerir hve mikid of haegur/hvass vindur Jolly er a dag 3-5,
    eftir bili dags. OPIN LYKKJA: notar vind FYRIR thessa leidrettingu
    (lokavindur - 'dw' ur lagaskranni), svo leidrettingin eltir ekki sjalfa
    sig. Gogn: hragagnasafn (sidustu DAYC_DAYS dagar) + maelingar."""
    import gzip
    ob = {o["time"]: o.get("windspeed") for o in (obs or []) if o.get("time")}
    now = datetime.now(timezone.utc)
    lo = now - timedelta(days=DAYC_DAYS)
    S = {}
    for p in sorted(ARCHIVE_RAW_DIR.glob("*/*.json.gz")):
        try:
            if datetime.strptime(p.parent.name + "-" + p.name[:5], "%Y-%m-%dT%H") \
                    .replace(tzinfo=timezone.utc) < lo - timedelta(days=1):
                continue
            with gzip.open(p) as f:
                r = json.loads(f.read().decode("utf-8"))
        except Exception:
            continue
        try:
            run = datetime.strptime(r["run"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        except Exception:
            continue
        if run < lo:
            continue
        J = r.get("jolly") or {}
        dw = {l.get("t"): (l.get("dw") or 0.0) for l in (r.get("layers") or [])}
        for i, t in enumerate(J.get("time") or []):
            w = (J.get("windspeed") or [None] * (i + 1))[i]
            o = ob.get(t)
            if w is None or o is None:
                continue
            L = (parse_t(t) - run).total_seconds() / 3600
            if L <= 48:
                continue
            h = int(t[11:13])
            e = (w - dw.get(t, 0.0)) - o
            if L <= 72:                          # dagur 3: klst +-1
                for dh in (-1, 0, 1):
                    S.setdefault((3, (h + dh) % 24), []).append(e)
            else:
                S.setdefault(day_slot(L, h), []).append(e)
    out = {}
    for k, es in S.items():
        if len(es) >= DAYC_MIN:
            c = sum(es) / (len(es) + DAYC_K)
            out[k] = max(-DAYC_CAP, min(DAYC_CAP, c))
    return out

def find_extremes(fc, extras, dates):
    """[v9.7] Ofgamerki: fyrir hvern dag, hve margar spar (af 9) syna
    hvassvidri, hvidur, mikla urkomu eda mikinn kulda. Hraar spar likananna,
    ekki blandan - svo storm sem fair spa sest tho medaltalid jafni hann ut."""
    src = {}
    if fc and fc.get("hourly"):
        hh = fc["hourly"]
        for k, api in MODELS.items():
            src[k] = (hh.get("time", []),
                      {"w": hh.get(f"windspeed_10m_{api}", []),
                       "g": hh.get(f"windgusts_10m_{api}", []),
                       "p": hh.get(f"precipitation_{api}", []),
                       "t": hh.get(f"temperature_2m_{api}", [])})
    for k, v in (extras or {}).items():
        if v and v.get("hourly"):
            hh = v["hourly"]
            src[k] = (hh.get("time", []),
                      {"w": hh.get("windspeed", []), "g": [],
                       "p": hh.get("precipitation", []), "t": hh.get("temperature", [])})
    now_s = fmt_t(datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0))
    kinds = (("stormur", "w", max, EXT_WIND, "Möguleiki á hvassviðri", "m/s"),
             ("hvidur", "g", max, EXT_GUST, "Möguleiki á snörpum hviðum", "m/s"),
             ("urkoma", "p", sum, EXT_PRECIP, "Möguleiki á mikilli úrkomu", "mm"),
             ("kuldi", "t", min, EXT_COLD, "Möguleiki á miklu frosti", "°C"))
    out = []
    for d in dates:
        for kind, key, agg, thr, label, unit in kinds:
            vals = []
            for k, (times, series) in src.items():
                a = series.get(key) or []
                xs = [a[i] for i, t in enumerate(times)
                      if t[:10] == d and t >= now_s and i < len(a) and a[i] is not None]
                if len(xs) < 3:
                    continue
                vals.append(round(agg(xs), 1))
            if not vals:
                continue
            hit = [x for x in vals if (x <= thr if kind == "kuldi" else x >= thr)]
            if len(hit) >= EXT_MIN_SRC:
                out.append({"date": d, "kind": kind, "label": label, "n": len(hit),
                            "of": len(vals), "unit": unit,
                            "max": (min(hit) if kind == "kuldi" else max(hit))})
    return out

def _lm_n(model, b):
    """[v9.7] Midgildi stadfestra para gjafa i holfi b."""
    lm = ((model or {}).get("lead_mae", {}) or {}).get(str(b)) or {}
    ns = sorted(v.get("n", 0) for k, v in lm.items()
                if isinstance(v, dict) and k != JOLLY_KEY)
    return ns[len(ns) // 2] if ns else 0

# --- TAKNAVAL --------------------------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [TAKN]  TAKN OG LYSINGAR
#  Hvada takn og ordalag birtist a vefnum fyrir gefnar adstaedur.
# ═══════════════════════════════════════════════════════════════════════

# [v8.3] ── URKOMUGERD: votlukuluhiti + lifandi mork ──
PT_SNOW_DEF, PT_RAIN_DEF = 0.6, 1.6     # Tw <= snjor -> snjor, Tw >= regn -> rigning
PT_HALF  = 0.5                          # halft slyddubil um laerda midju
PT_PRIOR = 20                           # vaegi sjalfgefinna marka (jafngildi n tilvika)
PT_LIMITS = {"snow": PT_SNOW_DEF, "rain": PT_RAIN_DEF, "n_snow": 0, "n_rain": 0,
             "src": "sjalfgefid"}
PTYPE_FILE = DATA_DIR / "ptype_history.json"

def _esat(t):
    return 6.112 * math.exp(17.62 * t / (243.12 + t))

def wet_bulb(t, td=None, rh=None, p=1000.0):
    """Votlukuluhiti (C) med helmingunaradferd a sálmalsjofnu.
    Skilar t ef raka vantar."""
    if t is None:
        return None
    try:
        if td is not None:
            e = _esat(min(td, t))
        elif rh is not None:
            e = _esat(t) * max(1.0, min(100.0, rh)) / 100.0
        else:
            return t
        lo, hi = t - 25.0, t
        for _ in range(40):
            tw = (lo + hi) / 2
            f = _esat(tw) - 6.6e-4 * (1 + 0.00115 * tw) * p * (t - tw) - e
            if f > 0: hi = tw
            else: lo = tw
        return round((lo + hi) / 2, 2)
    except (ValueError, OverflowError):
        return t

def precip_type(temp, tw=None):
    x = tw if tw is not None else temp
    if x is None: return "rain"
    if x <= PT_LIMITS["snow"]: return "snow"
    if x >= PT_LIMITS["rain"]: return "rain"
    return "sleet"

def fit_ptype_limits(obs):
    """[v8.3] Safnar maeldri urkomugerd (METAR) asamt votlukuluhita i
    ptype_history.json og laerir mork snjos/rigningar. Med litlum gognum
    er dregid ad sjalfgefnum morkum (0.6 / 1.6)."""
    try:
        hist = json.loads(PTYPE_FILE.read_text()) if PTYPE_FILE.exists() else []
    except Exception:
        hist = []
    seen = {h["time"] for h in hist}
    for o in obs or []:
        pt, t = o.get("ptype_ob"), o.get("temperature")
        if not pt or t is None or o["time"] in seen:
            continue
        rh = o.get("humidity"); td = o.get("dewpoint")
        tw = wet_bulb(t, rh=rh) if rh is not None else wet_bulb(t, td=td)
        hist.append({"time": o["time"], "t": t, "tw": tw, "pt": pt, "wx": o.get("wx", "")})
        seen.add(o["time"])
    hist = sorted(hist, key=lambda h: h["time"])[-5000:]
    try:
        save_json(PTYPE_FILE, hist)
    except Exception as _e:
        print(f"  (ptype_history ekki vistad: {_e})")
    sn = [h["tw"] for h in hist if h["pt"] == "snow" and h.get("tw") is not None]
    sl = [h["tw"] for h in hist if h["pt"] == "sleet" and h.get("tw") is not None]
    rn = [h["tw"] for h in hist if h["pt"] == "rain" and h.get("tw") is not None]

    def _split(lo, hi, c0):
        """[v8.8] Besta skilgildi c: 'lo' a ad vera <= c, 'hi' > c."""
        best = None
        for k in range(-20, 41):
            c = k / 10.0
            err = sum(1 for x in lo if x > c) + sum(1 for x in hi if x <= c)
            if best is None or err < best[0] or (err == best[0] and abs(c - c0) < abs(best[1] - c0)):
                best = (err, c)
        return best[1]

    # Snjomork: snjor a moti slyddu+rigningu. Upplysandi: snjor og slydda nalaegt morkunum.
    s_lim, n_s = PT_SNOW_DEF, len(sn) + len(sl)
    if n_s >= 5 and (sl or rn):
        c = _split(sn, sl + rn, PT_SNOW_DEF)
        s_lim = (n_s * c + PT_PRIOR * PT_SNOW_DEF) / (n_s + PT_PRIOR)
    # Rigningarmork: snjor+slydda a moti rigningu.
    r_lim, n_r = PT_RAIN_DEF, min(len(sn) + len(sl), len(rn))
    if n_r >= 5:
        c = _split(sn + sl, rn, PT_RAIN_DEF)
        r_lim = (n_r * c + PT_PRIOR * PT_RAIN_DEF) / (n_r + PT_PRIOR)
    s_lim = max(-1.0, min(1.5, s_lim))
    r_lim = max(s_lim + 0.3, min(3.0, r_lim))
    PT_LIMITS.update({"snow": round(s_lim, 2), "rain": round(r_lim, 2),
                      "n_snow": len(sn), "n_sleet": len(sl), "n_rain": len(rn),
                      "src": "laert" if (n_s >= 5 or n_r >= 5) else "sjalfgefid"})
    return PT_LIMITS

def determine_icon(cloud, precip, temp, is_day, vis, wind, cape=None, pt=None):
    dn = "day" if is_day else "night"
    p  = precip or 0
    if vis is not None and vis < 1000:
        return "fog" if vis < 400 else f"fog-{dn}"
    if (temp is not None and temp < 1 and wind is not None and wind > 10
            and p < 0.2 and vis is not None and vis < 5000):
        return "extreme-snow"
    if cape is not None and cape > 500 and p > 1.0:
        return f"thunderstorms-{dn}-rain" if (cloud is not None and cloud < 85) \
               else "thunderstorms-rain"
    if p > 0.05:
        if pt is None: pt = precip_type(temp)
        showery = cloud is not None and cloud < 80
        if pt == "rain" and p < 0.25 and not showery: return "drizzle"
        if p > 2.5: return f"extreme-{pt}"
        if showery: return f"partly-cloudy-{dn}-{pt}"
        return f"overcast-{pt}"
    if vis is not None and vis < 5000: return "mist"
    c = cloud if cloud is not None else 0
    if c >= 95: return "overcast"
    if c >= 80: return f"mostly-cloudy-{dn}"
    if c >= 55: return f"half-cloudy-{dn}"
    if c >= 30: return f"mostly-clear-{dn}"
    if c >= 10: return f"partly-cloudy-{dn}"
    return f"clear-{dn}"

def describe(cloud, precip, temp, vis, wind, cape=None, pt=None):
    p = precip or 0
    if vis is not None and vis < 1000:
        return "Frostþoka" if (temp is not None and temp < 0) else "Þoka"
    if (temp is not None and temp < 1 and wind is not None and wind > 10
            and p < 0.2 and vis is not None and vis < 5000):
        return "Skafrenningur"
    if cape is not None and cape > 500 and p > 1.0:
        return "Þrumuveður"
    if p > 0.05:
        showery = cloud is not None and cloud < 80
        if pt is None: pt = precip_type(temp)
        if pt == "snow":
            if showery:  return "Él"
            if p > 2.5:  return "Mikil snjókoma"
            return "Snjókoma"
        if pt == "sleet":
            return "Slydduél" if showery else "Slydda"
        if p < 0.25 and not showery: return "Súld"
        if showery:  return "Skúrir"
        if p > 2.5:  return "Mikil rigning"
        return "Rigning"
    if vis is not None and vis < 5000: return "Mistur"
    c = cloud if cloud is not None else 0
    if c >= 95: return "Alskýjað"
    if c >= 80: return "Að mestu skýjað"
    if c >= 55: return "Hálfskýjað"
    if c >= 30: return "Skýjað að hluta"
    if c >= 10: return "Léttskýjað"
    return "Heiðskírt"

# Traust a SPADA vindatt eftir spalengd. Skilyrt bias velur reit eftir
# spadri att - en su spa er ovissari eftir thvi sem lengra er spad. A 48
# klst getur attin verid ollu skokk og tha veljum vid RANGAN reit og
# beitum rangri leidrettingu. Thess vegna veikjum vid skilyrt bias med
# spalengd: full ahrif <= 6 klst (attin thekkist vel), fjarandi eftir thad.
# ═══════════════════════════════════════════════════════════════════════
#  [BIAS]  BIAS-LEIDRETTING (hiti / vindur / att)
#  Skilyrt bias eftir reit, shrinkage, spalengdartraust. member_bias() er
#  EINA leidin inn - baedi spain og sannleiksmaelirinn nota hana.
# ═══════════════════════════════════════════════════════════════════════

COND_LEAD_TRUST = {"1": 1.00, "3": 1.00, "6": 0.90,
                   "12": 0.65, "24": 0.40, "48": 0.20}

def cond_bias_value(model, m, bs, cell, var, general):
    """
    Skilyrt bias fyrir reit 'cell' og breytu 'var', blandad vid almenna
    bias-id 'general' med tvennskonar shrinkage:
      1) gagna-shrinkage: w_n = n/(n+K) - thynnri reitur, minna traust
      2) spalengdar-shrinkage: w_lead - lengri spalengd, minna traust a
         SPADA att sem valdi reitinn
    Ef reiturinn er tomur eda naest ekki i hann er almenna bias-id notad.
    Tryggir ad skilyrt bias verdi ALDREI verra en oskilyrt.
    """
    if cell is None:
        return general
    c = (model.get("cond_bias", {}).get(m, {}).get(bs, {}) or {}).get(cell)
    if not c:
        return general
    e = c.get(var)
    if not e or e["n"] < COND_MIN_N:
        return general
    # b_reitur er MEDALSKEKKJA (spa-maeling); leidrettingin er neikvaed
    measured = -(e["sum"] / e["n"])
    n = e["n"]
    w_n    = n / (n + COND_SHRINK_K)
    w_lead = COND_LEAD_TRUST.get(bs, 0.5)
    w = w_n * w_lead
    _cap = MEMBER_BIAS_CAP.get(var)
    if _cap is not None:
        measured = max(-_cap, min(_cap, measured))
    return w * measured + (1 - w) * general

# --- URKOMUTHROSKULDUR ---------------------------------------------------
# Likon spa oft litilli urkomu sem aldrei fellur ("drizzle bias"). Ad laera
# adeins KVARDA lagar thad ekki - flot 0.2 mm allan solarhringinn faer godan
# heildarkvarda en er gagnslaus. Vid laerum thvi throskuld: undir honum er
# spain sett i null.
#
# ATH: throskuldurinn er valinn a F1, EKKI MAE. MAE heldur afram ad lakka
# eftir thvi sem throskuldurinn haekkar (a endanum "alltaf thurrt" = lagsta
# MAE thegar urkoma er strjal) - en tha missir spain raunverulega urkomu.
# F1 jafnvaegir "missa ekki" og "spa ekki folsku".
PRECIP_GRID   = [0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.70, 1.00]
PRECIP_WET    = 0.05     # mm - hvad telst "urkoma" vid mat
PRECIP_MIN_N  = 40       # por adur en laerdur throskuldur er notadur

# ═══════════════════════════════════════════════════════════════════════
#  [URKOMA]  URKOMA
#  Throskuldur fintilltur a F1 (ekki MAE), kvardi, og eigin reitur:
#  vindatt x THRYSTITHROUN, thvi urkoma raest af laegdum en ekki
#  solarhringssveiflu.
# ═══════════════════════════════════════════════════════════════════════

def update_precip_threshold(model, m, bs, pairs):
    """Uppfaerir tp/fp/fn talningar fyrir hvern kandidat-throskuld."""
    if not pairs: return
    store = model.setdefault("precip_thr", {}) \
                 .setdefault(m, {}).setdefault(bs, {})
    for ob, fcv in pairs:
        if ob is None or fcv is None: continue
        wet_ob = ob >= PRECIP_WET
        for t in PRECIP_GRID:
            k = f"{t:.2f}"
            c = store.setdefault(k, {"tp": 0, "fp": 0, "fn": 0, "n": 0})
            wet_fc = fcv >= max(t, PRECIP_WET)
            if   wet_fc and wet_ob: c["tp"] += 1
            elif wet_fc:            c["fp"] += 1
            elif wet_ob:            c["fn"] += 1
            c["n"] += 1

def precip_threshold(model, m, bs):
    """Throskuldur sem hamarkar F1. Fellur a 0 ef gogn eru of thunn."""
    store = (model.get("precip_thr", {}).get(m, {}) or {}).get(bs)
    if not store: return 0.0
    best_t, best_f1 = 0.0, -1.0
    for k, c in store.items():
        if c["n"] < PRECIP_MIN_N: continue
        den = 2 * c["tp"] + c["fp"] + c["fn"]
        f1 = (2 * c["tp"] / den) if den else 0.0
        if f1 > best_f1:
            best_f1, best_t = f1, float(k)
    return best_t if best_f1 >= 0 else 0.0

# [v7.6] Urkomustudlar per likan voru laerdir af ~2 dogum af maelingum (fyrir
# v6.7 var urkoma aldrei maeld) og nadu allt ad x6.7 - spain fyrir 1. okt var
# 56 mm thegar likonin sogdu 10-25 mm. Studullinn for FRAMHJA APPLY_MEMBER_BIAS.
# Nu: studull = 1 nema rofinn se virkur, og tha adeins innan [0.5, 2.0].
PRECIP_SCALE_CAP = (0.5, 2.0)
def _precip_scale(sc):
    if not APPLY_MEMBER_BIAS.get("urkoma"):
        return 1.0
    lo, hi = PRECIP_SCALE_CAP
    return max(lo, min(hi, sc if sc is not None else 1.0))

def apply_precip(raw, scale, thr):
    """Setur i null undir throskuldi, kvardar annars."""
    if raw is None: return None
    if not APPLY_MEMBER_BIAS.get("urkoma"):   # [v7.6] ekki laerdur throskuldur heldur
        return round(max(0.0, raw), 2)
    if raw < thr:   return 0.0
    return round(max(0.0, raw * scale), 2)


# ═══════════════════════════════════════════════════════════════════════
#  [SKY]  SKYJAHULA
#  Flokkabundin leidretting (EKKI einfold samlagning eins og hinar breyturnar).
#  total_cloud() = HAMARKSSKORUN: lasky 10% + hasky 50% er 50%, ekki 60%.
# ═══════════════════════════════════════════════════════════════════════

# [v6.2] SKY-LEIÐRÉTTING FÆR SÖMU VARNIR OG HITI/VINDUR/ÁTT HAFA.
#
# Djúp rannsókn á vindi (v6.0-6.1) og hita (v5.9) fann ad ský var EINA
# breytan sem hafdi HVORKI spalengdar-deyfingu NE thak a leidrettingunni -
# `shift = obs_mean - fc_mean` var beitt AD FULLU, oháð thvi hve langt var
# spad eda hve mörg (en yfir MIN_CLOUD_N) pör lágu ad baki. Sky hefur verid
# versta breytan allan timann (-100% vid ALLAR spalengdir samtimis, ekki
# bara sumar eins og hiti/vindur) - thetta strukturlega gap er trúverdug
# skýring, sannreynt með sömu röksemd og virkadi fyrir member_bias:
CLOUD_LEAD_TRUST = {"1": 1.00, "3": 1.00, "6": 0.90,
                     "12": 0.65, "24": 0.40, "48": 0.20}
CLOUD_SHIFT_CAP  = 35.0   # prósentustig - hærra en nokkurt núverandi gildi
# [v6.8] Flokkaleiðrétting SLÖKKT - endurspilun (390-403 pör/spálengd): flöt
# bias-leiðrétting per líkan er betri á ÖLLUM spálengdum (29-32% á móti
# 30-34% fyrir birta Jolly). correct_cloud notar því aðeins flata bias.
CLOUD_USE_CATEGORY = False

def correct_cloud(raw, model, m, bs):
    """
    Leidrettir skyjahulu med flokkabundnu viki. Fellur aftur a flata
    bias-leidrettingu ef flokkurinn hefur ekki nog gogn, og klemmir
    nidurstoduna i 0-100.

    [v6.2] shift er nu (1) DEYFT eftir spalengd - somu rök og fyrir
    member_bias: flokkurinn er valinn ur EIGIN SPA likansins, sem verdur
    ovissari eftir thvi sem lengra er spad - og (2) THAKID vid
    CLOUD_SHIFT_CAP sem oryggisnet gegn utlogum i thunnum flokkum.
    """
    if raw is None:
        return None
    flat = model["bias"][m][bs].get("sky", 0.0)
    fk   = cloud_class(raw)
    e    = (model.get("cloud_map", {}).get(m, {}).get(bs, {}) or {}).get(fk)
    if CLOUD_USE_CATEGORY and e and e.get("n", 0) >= MIN_CLOUD_N:
        fc_mean  = e["fc_sum"]  / e["n"]
        obs_mean = e["obs_sum"] / e["n"]
        shift    = (obs_mean - fc_mean) * CLOUD_LEAD_TRUST.get(bs, 0.5)
    else:
        shift = flat
    shift = max(-CLOUD_SHIFT_CAP, min(CLOUD_SHIFT_CAP, shift))
    return int(round(min(100.0, max(0.0, raw + shift))))


def total_cloud(low, mid, high, fallback=None):
    """
    Heildarskyjahula ur lagskiptingu med HAMARKSSKORUN.

    Sky leggjast EKKI saman. Ef lasky eru 10% og hasky 50% er heildin 50%,
    ekki 60% - hasky liggja OFAN a laskyjum sed fra jordu, svo their deila
    sama himni. Retta samlagningin er hamark, ekki summa.

    Thetta samsvarar lika thvi sem METAR gerir: OKTU-flokkarnir eru
    UPPSAFNADIR og vid tokum max af logunum. Adur notudum vid 'cloud_cover'
    fra likonunum sem nota HAMARKS-SLEMBISKORUN (max-random overlap) og
    skilar KERFISBUNDID HAERRI tolu en METAR gaeti nokkurn tima maelt.
    Nu nota badir sama reglu og samanburdurinn verdur rettur.
    """
    lags = [x for x in (low, mid, high) if x is not None]
    if not lags:
        return fallback
    return max(lags)

def cloud_class(pct):
    if pct is None: return None
    if pct < 10: return "heidskirt"
    if pct < 30: return "lettskyjad"
    if pct < 55: return "skyjad_hluta"
    if pct < 80: return "halfskyjad"
    if pct < 95: return "mestu_skyjad"
    return "alskyjad"

# --- 1. METAR --------------------------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [MAELING]  RAUNMAELINGAR - METAR OG VEDUR.IS
#  METAR (sky, oktur) og api.vedur.is stod 4271 (hiti/vindur/att/thrystingur).
# ═══════════════════════════════════════════════════════════════════════

CLOUD_OKTAS = {"FEW": 19, "SCT": 44, "BKN": 75, "OVC": 100}

_WX_RE = re.compile(r"(?<!\S)(?:[+-]|VC)?(?:SH|TS|FZ|BL|DR|MI|BC|PR)?((?:DZ|RA|SN|SG|PL|GS|GR|UP)+)(?!\S)")

def metar_ptype(line):
    """[v8.3] Urkomugerd ur METAR-vedurkoda: (snow|sleet|rain|None, kodar)."""
    body = line.split(" RMK")[0]
    codes = [m.group(0) for m in _WX_RE.finditer(body)]
    if not codes:
        return None, ""
    s = "".join(m for m in codes)
    has_s = any(x in s for x in ("SN", "SG", "PL", "GS"))
    has_r = any(x in s for x in ("RA", "DZ"))
    pt = "sleet" if (has_s and has_r) else ("snow" if has_s else ("rain" if has_r else None))
    return pt, " ".join(codes)

def parse_metar(line):
    try:
        if ICAO not in line[:24]: return None
        m = re.search(r"\b(\d{2})(\d{2})(\d{2})Z\b", line)
        if not m: return None
        day, hh = int(m.group(1)), int(m.group(2))
        now = datetime.now(timezone.utc)
        yr, mo = now.year, now.month
        if day > now.day + 5:
            mo -= 1
            if mo == 0: mo, yr = 12, yr - 1
        try:
            dt = datetime(yr, mo, day, hh, 0, tzinfo=timezone.utc)
        except ValueError:
            return None

        layers = [{"type": c.group(1), "base_ft": int(c.group(2)) * 100,
                   "cb": c.group(3) or None}
                  for c in re.finditer(r"\b(FEW|SCT|BKN|OVC)(\d{3})(CB|TCU)?\b", line)]

        if re.search(r"\b(SKC|CLR|NSC|NCD|CAVOK)\b", line):
            cover, base = 0, None
        elif layers:
            cover = max(CLOUD_OKTAS[l["type"]] for l in layers)
            base  = min(l["base_ft"] for l in layers)
        else:
            vv = re.search(r"\bVV(\d{3})\b", line)
            cover, base = (100, int(vv.group(1)) * 100) if vv else (None, None)

        vis = 10000 if "CAVOK" in line else None
        if vis is None:
            vm = re.search(r"\s(\d{4})\s", line)
            if vm:
                vis = int(vm.group(1))
                if vis == 9999: vis = 10000

        temp = dew = None
        tm = re.search(r"\s(M?\d{2})/(M?\d{2})\s", line)
        if tm:
            cv = lambda s: -int(s[1:]) if s.startswith("M") else int(s)
            temp, dew = cv(tm.group(1)), cv(tm.group(2))

        wkt = wdir = None
        wm = re.search(r"\b(\d{3}|VRB)(\d{2,3})(G\d{2,3})?KT\b", line)
        if wm:
            wdir = None if wm.group(1) == "VRB" else int(wm.group(1))
            wkt  = int(wm.group(2))

        return {"time": fmt_t(dt), "cloud_cover": cover, "cloud_base_ft": base,
                # [v6.9] sjalfvirkt skeyti? NCD = "no cloud detected" (aðeins AUTO):
                # maelirinn ser yfirleitt ekki ofar en ~3-4 km
                "metar_auto": bool(re.search(r"\bAUTO\b", line)),
                "metar_ncd": bool(re.search(r"\bNCD\b", line)),
                "ptype_ob": metar_ptype(line)[0], "wx": metar_ptype(line)[1],
                "cloud_layers": layers, "visibility": vis, "temperature": temp,
                "dewpoint": dew,
                "windspeed": round(wkt * 0.514444, 1) if wkt is not None else None,
                "winddirection": wdir}
    except Exception:
        return None

def fetch_metar():
    print(f"METAR {ICAO}:")
    url = f"https://aviationweather.gov/api/data/metar?ids={ICAO}&format=raw&hours=24"
    try:
        raw = fetch_url(url, as_text=True, timeout=20)
        obs = [p for p in (parse_metar(l) for l in raw.strip().split("\n") if l.strip()) if p]
        if not obs: raise ValueError("engar faerslur")

        # [MIKILVAEGT] aviationweather skilar faerslum i OSKILGREINDRI rod -
        # i raun NYJUSTU FYRST. Adur tokum vid obs[-1] sem "nyjustu" og
        # fengum tha ELSTU faersluna, nakvaemlega 24 klst gamla. Jolly laerdi
        # thvi skyjahulu af GAERDEGINUM og pardi hana vid spar dagsins.
        # Nu rodum vid EFTIR TIMA svo rodin i svarinu skipti engu mali.
        obs.sort(key=lambda o: o["time"])
        l = obs[-1]

        # Vidvorun ef nyjasta faerslan er ovaenta gomul (t.d. stodin nidri)
        try:
            age_h = (datetime.now(timezone.utc)
                     - parse_t(l["time"])).total_seconds() / 3600.0
        except Exception:
            age_h = None
        aldur = f" | aldur {age_h:.1f} klst" if age_h is not None else ""
        print(f"  OK {len(obs)} faerslur | nyjust {l['time']} "
              f"sky={l['cloud_cover']}% botn={l['cloud_base_ft']}ft{aldur}")
        if age_h is not None and age_h > 3:
            print(f"  VARUD: nyjasti METAR er {age_h:.1f} klst gamall "
                  f"- skyjagogn gaetu verid urelt")
            warn(f"METAR {age_h:.1f} klst gamall (aetti <1) - "
                 f"skyjalaerdomur i haettu", alvarlegt=(age_h > 12))
        return obs
    except Exception as e:
        print(f"  VILLA: {e}")
        return []

# --- 2. MAELINGAR ----------------------------------------------------------
def fetch_and_store_observations(metar_obs):
    print("MAELING stod 4271 (Egilsstadaflugvollur):")
    path = DATA_DIR / "obs_history.json"
    hist = load_json(path, [])
    by_t = {h["time"]: h for h in hist}
    fresh = []   # timapunktar sem uppfaerdust nuna

    # OPINBERT API Vedurstofunnar (api.vedur.is). Kom i stad apis.is sem
    # var thridja-adila millilidur med utrunnid vottord og 502-villur.
    # Stodin heitir 4271 i thessu API (sjalfvirk flugvallarstod) en 571 i
    # eldri kerfum - sami stadur, Egilsstadaflugvollur.
    # Reitir: t=hiti, f=vindur, fg=hvida, d=vindatt(gradur), d_txt=att(texti),
    #         r=urkoma, rh=raki, p=thrystingur, tx/tn=haest/laegst hiti.
    AWS_ID = 4271
    url = (f"https://api.vedur.is/weather/observations/aws/hour/latest"
           f"?station_id={AWS_ID}")

    def _num(r, k):
        v = r.get(k)
        if v is None:
            return None
        try:
            return float(v)
        except (TypeError, ValueError):
            return None

    got_aws = False
    try:
        data = fetch_url(url)
        # Svar er fylki af stodvum (her bara ein). Finna 4271.
        rows = data if isinstance(data, list) else data.get("results", [])
        row = next((x for x in rows if x.get("station") == AWS_ID), None)
        if row is None and rows:
            row = rows[0]
        if row:
            # Timi kemur t.d. "2026-08-14T07:00:00" (UTC)
            raw_t = str(row.get("time", "")).strip().replace(" ", "T")
            dt = datetime.fromisoformat(raw_t)
            t  = fmt_t(dt.replace(tzinfo=timezone.utc))
            # Vindatt: nota gradur (d) beint ef til, annars texta (d_txt)
            wd = _num(row, "d")
            if wd is None:
                wd = dir_to_deg(row.get("d_txt", ""))
            rec = by_t.get(t, {"time": t})
            rec.update({"temperature": _num(row, "t"),
                        "windspeed": _num(row, "f"),
                        "windgust": _num(row, "fg"),
                        "winddirection": wd,
                        # [v6.7] 4271 maelir EKKI urkomu (r=null) - ekki skrifa
                        # yfir urkomu fra stod 571 med tomu gildi
                        "precipitation": (_num(row, "r") if _num(row, "r") is not None
                                          else by_t.get(t, {}).get("precipitation")),
                        "humidity": _num(row, "rh"),
                        "pressure": _num(row, "p"),
                        "temp_max": _num(row, "tx"),
                        "temp_min": _num(row, "tn"),
                        "dewpoint": _num(row, "td"),
                        "source": "vedur.is-4271"})
            by_t[t] = rec
            fresh.append(t)
            got_aws = True
            print(f"  OK {t} | hiti={rec['temperature']}"
                  f" vindur={rec['windspeed']} att={rec['winddirection']}")
        else:
            print("  Engar nidurstodur fra api.vedur.is")
    except Exception as e:
        print(f"  VILLA api.vedur.is: {e}")

    # [v6.7] URKOMA FRA STOD 571 (xmlweather). Sjalfvirka stodin 4271 skilar
    # r=null - hun hefur ENGAN urkomumaeli. Langtimasafnid syndi 0% skrada
    # urkomu i 26.586 linum: urkomuspain hafdi ALDREI verid sannreynd. Sami
    # stadur (Egilsstadaflugvollur) skilar urkomu sidustu klst (R) i
    # athuganakerfi Vedurstofunnar undir numeri 571.
    try:
        _u = ("https://xmlweather.vedur.is/?op_w=xml&type=obs&lang=is"
              "&view=xml&ids=571&params=R&time=1h&anytime=1")
        with urllib.request.urlopen(_u, timeout=20) as _r:
            _root = ET.fromstring(_r.read())
        _st = _root.find("station")
        _tm = (_st.findtext("time") or "").strip() if _st is not None else ""
        _rv = (_st.findtext("R") or "").strip().replace(",", ".") if _st is not None else ""
        if _tm and _rv:
            _t = fmt_t(datetime.strptime(_tm, "%Y-%m-%d %H:%M:%S")
                       .replace(tzinfo=timezone.utc))
            _rec = by_t.get(_t, {"time": _t})
            _rec["precipitation"] = float(_rv)
            _rec["precip_source"] = "vedur.is-571"
            by_t[_t] = _rec
            if _t not in fresh: fresh.append(_t)
            print(f"  URKOMA stod 571: {_t} | {float(_rv):.1f} mm/klst")
        else:
            print("  URKOMA stod 571: engin gogn")
    except Exception as e:
        print(f"  VILLA urkoma stod 571: {e}")

    if not got_aws:
        print("  (nota METAR skyjagogn eingongu thennan hringinn)")
        warn("engin maeling fra stod 4271 - hiti/vindur laerast ekki")

    n_metar = 0
    for m in metar_obs:
        t   = m["time"]
        rec = by_t.get(t, {"time": t})
        for k in ("cloud_cover", "cloud_base_ft", "cloud_layers",
                  "visibility", "metar_auto", "metar_ncd",
                  "ptype_ob", "wx"):
            rec[k] = m.get(k)
        for k in ("temperature", "windspeed", "winddirection", "dewpoint"):
            if rec.get(k) is None: rec[k] = m[k]
        rec["has_metar"] = True
        by_t[t] = rec
        if t not in fresh: fresh.append(t)
        n_metar += 1
    if n_metar:
        print(f"  METAR skyjagogn a {n_metar} timapunkta")

    hist = sorted(by_t.values(), key=lambda x: x["time"])[-OBS_HISTORY_HOURS:]
    save_json(path, hist)
    n_cloud = sum(1 for h in hist if h.get("cloud_cover") is not None)
    print(f"  {len(hist)} maelingar geymdar ({n_cloud} med skyjahulu)")
    return hist, fresh

# --- 3. SPAGJAFAR ----------------------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [SOKN]  GAGNASOKN FRA GJOFUM
#  Open-Meteo (7 likon), MET Norway, HARMONIE ur XML Vedurstofunnar.
# ═══════════════════════════════════════════════════════════════════════

# [v8.6] ── HNJUKATHEYSVISAR: haloftavindur + thrystimunur yfir halendid ──
FOEHN_UP = (63.79, -18.05)   # Kirkjubaejarklaustur - handan halendisins i SV-att
FOEHN = {}                   # gildistimi -> {ws850, wd850, t850, dpk}

def fetch_foehn():
    """[v8.6] ECMWF: vindur/hiti i 850 hPa yfir Egilsstodum og sjavarmals-
    thrystingur vid Egilsstadi og Klaustur. dpk = p(Klaustur) - p(Egilsstadir):
    jakvaett = loft rekid yfir halendid ur SV (hnjukatheysadstaedur)."""
    global FOEHN
    url = (f"https://api.open-meteo.com/v1/forecast?latitude={LAT},{FOEHN_UP[0]}"
           f"&longitude={LON},{FOEHN_UP[1]}&models=ecmwf_ifs025&timezone=UTC"
           f"&wind_speed_unit=ms&past_days=1&forecast_days=4"
           f"&hourly=pressure_msl,wind_speed_850hPa,wind_direction_850hPa,temperature_850hPa")
    try:
        d = fetch_url(url)
        a, b = d[0]["hourly"], d[1]["hourly"]
        out = {}
        for i, t in enumerate(a["time"]):
            pe, pk = a["pressure_msl"][i], b["pressure_msl"][i]
            out[t] = {"ws850": a["wind_speed_850hPa"][i], "wd850": a["wind_direction_850hPa"][i],
                      "t850": a["temperature_850hPa"][i],
                      "dpk": round(pk - pe, 2) if pe is not None and pk is not None else None}
        FOEHN = out
        nowk = fmt_t(datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0))
        f0 = out.get(nowk, {})
        print(f"HNJUKATHEYSVISAR: {len(out)} klst | nuna 850hPa {f0.get('ws850')} m/s "
              f"fra {f0.get('wd850')} gr, thrystimunur Klaustur-Egs {f0.get('dpk')} hPa")
    except Exception as e:
        print(f"  (hnjukatheysvisar sleppt: {e})")

def fetch_forecasts():
    print("OPEN-METEO:")
    url = (f"https://api.open-meteo.com/v1/forecast"
           f"?latitude={LAT}&longitude={LON}"
           f"&hourly={HOURLY_VARS}"
           f"&models={','.join(MODELS.values())}"
           f"&past_days=1&forecast_days=6"
           f"&timezone=UTC&wind_speed_unit=ms")
    global OM_FALLBACK
    try:
        d = None
        _n = len(OM_RETRY_WAITS) + 1        # [v9.5] 6 tilraunir a ~12 min
        for _try in range(_n):
            try:
                d = fetch_url(url, timeout=45)
                break
            except Exception as _e:
                if _try == _n - 1: raise
                _w = OM_RETRY_WAITS[_try]
                print(f"  (tilraun {_try + 1} mistokst: {_e} - reyni aftur eftir {_w} sek)")
                import time as _time
                _time.sleep(_w)
        print(f"  OK {len(d['hourly']['time'])} timapunktar"
              + (f" (tilraun {_try + 1})" if _try else ""))
        for k, api in MODELS.items():
            t = d["hourly"].get(f"temperature_2m_{api}", [])
            n = len([x for x in t if x is not None])
            print(f"    {k:6s} {n:4d} gildi" + ("" if n else "   <-- ENGIN GOGN"))
        return d
    except Exception as e:
        print(f"  VILLA: {e}")
        # [v9.5] VARALEID: sidustu Open-Meteo gogn ur hragagnasafninu
        try:
            d, age, src = om_from_archive()
        except Exception as _e:
            d, age, src = None, None, None
            print(f"  varaleid mistokst: {_e}")
        try:
            Path(".om_fallback").write_text(str(e))   # -> GitHub raesir nyja keyrslu
        except Exception:
            pass
        if d:
            OM_FALLBACK = {"from": src, "age_h": round(age, 1), "error": str(e)[:120]}
            print(f"  VARALEID: nota Open-Meteo gogn fra {src} ({age:.1f} klst gomul)")
            for k, api in MODELS.items():
                t = d["hourly"].get(f"temperature_2m_{api}", [])
                n = len([x for x in t if x is not None])
                print(f"    {k:6s} {n:4d} gildi (eldri gogn)")
            return d
        return None

WEATHER_TO_CLOUD = {
    "heiðskírt": 5, "léttskýjað": 30, "hálfskýjað": 50, "skýjað": 70,
    "alskýjað": 95, "þoka": 100, "rigning": 90, "skúrir": 70,
    "snjókoma": 90, "él": 70, "slydda": 90, "súld": 85,
}

def fetch_metno():
    """
    Saekir spa fra MET Norway (Vedurstofa Noregs) locationforecast 2.0.

    'complete' gefur skyjahulu i threm haedum, thokuhlutfall og daggarmark -
    einmitt thaer breytur sem vid notum i skyjaspana.

    Skilmalar api.met.no:
      - Einkennandi User-Agent med tengilid, annars 403
      - Hnit mest 4 aukastafir, annars 403
      - If-Modified-Since svo vid saekjum ekki obreytt efni

    Vid geymum THATTAD nidurstodu i skyndiminni (ekki hraa svarid) svo
    skrain se litil, og notum hana ef svarid er 304 Not Modified.
    """
    print("MET NORWAY (api.met.no):")
    cache_path = DATA_DIR / "metno_cache.json"
    cache = load_json(cache_path, {})

    headers = {"User-Agent": METNO_UA}
    if cache.get("last_modified"):
        headers["If-Modified-Since"] = cache["last_modified"]

    try:
        data, meta = fetch_url(METNO_URL, headers=headers, with_meta=True)
    except urllib.error.HTTPError as e:
        hint = ""
        if e.code == 403:
            hint = " (User-Agent eda hnitanakvaemni - sja skilmala)"
        elif e.code == 429:
            hint = " (of margar beidnir)"
        print(f"  VILLA HTTP {e.code}{hint}")
        if cache.get("hourly"):
            print(f"  Nota skyndiminni ({len(cache['hourly']['time'])} timapunktar)")
            return {"hourly": cache["hourly"]}
        return None
    except Exception as e:
        print(f"  VILLA: {e}")
        if cache.get("hourly"):
            print("  Nota skyndiminni")
            return {"hourly": cache["hourly"]}
        return None

    if meta.get("status") == 304:
        if cache.get("hourly"):
            print(f"  304 obreytt - skyndiminni "
                  f"({len(cache['hourly']['time'])} timapunktar)")
            return {"hourly": cache["hourly"]}
        print("  304 en ekkert skyndiminni")
        return None

    try:
        series = data["properties"]["timeseries"]
    except (KeyError, TypeError):
        print("  Ovaent gagnasnid")
        return None

    h = {"time": [], "temperature": [], "windspeed": [], "winddirection": [],
         "precipitation": [], "cloud_cover": [], "cloud_low": [],
         "cloud_mid": [], "cloud_high": [], "fog": [], "dewpoint": []}

    for e in series:
        t = e.get("time", "")
        if not t: continue
        try:
            dt = datetime.fromisoformat(t.replace("Z", "+00:00"))
        except ValueError:
            continue
        det = (e.get("data", {}).get("instant", {}).get("details", {}) or {})
        # Urkoma er i next_1_hours; naest 6 klst eftir ~2.5 daga
        nxt = e.get("data", {}).get("next_1_hours") or {}
        prec = (nxt.get("details", {}) or {}).get("precipitation_amount")
        if prec is None:
            n6 = e.get("data", {}).get("next_6_hours") or {}
            p6 = (n6.get("details", {}) or {}).get("precipitation_amount")
            prec = round(p6 / 6.0, 2) if p6 is not None else None

        h["time"].append(fmt_t(dt.astimezone(timezone.utc)))
        h["temperature"].append(det.get("air_temperature"))
        h["windspeed"].append(det.get("wind_speed"))
        h["winddirection"].append(det.get("wind_from_direction"))
        h["precipitation"].append(prec)
        h["cloud_cover"].append(det.get("cloud_area_fraction"))
        h["cloud_low"].append(det.get("cloud_area_fraction_low"))
        h["cloud_mid"].append(det.get("cloud_area_fraction_medium"))
        h["cloud_high"].append(det.get("cloud_area_fraction_high"))
        h["fog"].append(det.get("fog_area_fraction"))
        h["dewpoint"].append(det.get("dew_point_temperature"))

    if not h["time"]:
        print("  Engir timapunktar")
        return None

    save_json(cache_path, {"last_modified": meta.get("last_modified"),
                           "expires": meta.get("expires"),
                           "fetched": datetime.now(timezone.utc).isoformat(),
                           "hourly": h})
    n_cloud = len([x for x in h["cloud_cover"] if x is not None])
    # Skref eru 1 klst i ~2.5 daga, sidan 6 klst
    print(f"  OK {len(h['time'])} timapunktar ({n_cloud} med skyjahulu)")
    return {"hourly": h}

def fetch_harmonie():
    print("HARMONIE (Vedurstofa):")
    url = (f"https://xmlweather.vedur.is/?op_w=xml&type=forec"
           f"&lang=is&view=xml&ids={STATION_ID}")
    try:
        root = ET.fromstring(fetch_url(url, as_text=True))
        h = {"hourly": {"time": [], "temperature": [], "windspeed": [],
                        "winddirection": [], "precipitation": [], "cloud_cover": []}}
        for fc in (root.findall(".//forecast") or root.findall("forecast")):
            ft = fc.get("ftime") or fc.findtext("ftime", "")
            if not ft: continue
            try:
                dt = datetime.strptime(ft.strip(), "%Y-%m-%d %H:%M:%S")
            except Exception:
                try:
                    dt = datetime.fromisoformat(ft.strip().replace(" ", "T"))
                except Exception:
                    continue
            dt = dt.replace(tzinfo=timezone.utc)
            def gv(tag):
                v = fc.get(tag) or fc.findtext(tag, "")
                try:
                    return float(v) if v and v.strip() not in ("", "-") else None
                except Exception:
                    return None
            h["hourly"]["time"].append(fmt_t(dt))
            h["hourly"]["temperature"].append(gv("T"))
            h["hourly"]["windspeed"].append(gv("F"))
            h["hourly"]["precipitation"].append(gv("R"))
            h["hourly"]["winddirection"].append(
                dir_to_deg(fc.get("D", "") or fc.findtext("D", "")))
            w  = (fc.get("W", "") or fc.findtext("W", "") or "").lower().strip()
            # [VILLA LAGFAERD v4.6] Adur: next(... if k in w) sem skiladi
            # FYRSTU samsvorun i ordabokarrod. "skyjad" er HLUTI af
            # "alskyjad" og kom a undan - svo ALSKYJAD fekk 70% i stad 95%
            # i hvert einasta skipti. Nu tokum vid LENGSTU samsvorun, sem
            # er alltaf su nakvaemasta.
            _hits = [(k, v) for k, v in WEATHER_TO_CLOUD.items() if k in w]
            cc = max(_hits, key=lambda kv: len(kv[0]))[1] if _hits else None
            h["hourly"]["cloud_cover"].append(cc)
            if not h["hourly"]["time"]: raise ValueError("engir timapunktar")
        nc = len([x for x in h["hourly"]["cloud_cover"] if x is not None])
        print(f"  OK {len(h['hourly']['time'])} timapunktar "
              f"({nc} med skyjahulu ur vedurtexta - grof)")
        return h
    except Exception as e:
        print(f"  VILLA: {e}")
        return None

# --- 4. GEYMA SPA TIL STADFESTINGAR ---------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [SAFN]  SPASAFN - GEYMSLA TIL STADFESTINGAR
#  Geymir HRAA spa vid utgafu, lyklad a GILDISTIMA. Kjarninn i thvi ad
#  6-klst spa se borin saman vid maelingu 6 klst sidar.
# ═══════════════════════════════════════════════════════════════════════

def archive_forecast(fc, extras):
    """
    Skrifar HRAA likanaspa (an bias-leidrettingar) i forecast_archive.json
    fyrir thaer spalengdir sem vid stadfestum sidar.

    Uppbygging:
      { valid_time: { lead: { issue: str, models: { m: {t,w,p,c} } } } }
    """
    _pmsl_series = mean_series(fc, "pressure_msl")
    print("SPASAFN:")
    path = DATA_DIR / "forecast_archive.json"
    arch = load_json(path, {})

    now   = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    issue = fmt_t(now)
    ft    = fc["hourly"]["time"] if fc else []
    et    = {k: (v["hourly"]["time"] if v else [])
             for k, v in extras.items()}

    n_new = 0
    for lead in LEAD_BUCKETS:
        vt_dt = now + timedelta(hours=lead)
        vt    = fmt_t(vt_dt)
        models = {}

        if fc and vt in ft:
            i = ft.index(vt)
            for m, api in MODELS.items():
                def g(key):
                    a = fc["hourly"].get(f"{key}_{api}", [])
                    return a[i] if i < len(a) else None
                # Heildarhula med HAMARKSSKORUN ur logunum thremur, svo
                # hun se sambaerileg vid METAR. Fellur a 'cloud_cover'
                # likansins ef login vantar.
                rec = {"t": g("temperature_2m"), "w": g("windspeed_10m"),
                       "d": g("winddirection_10m"),
                       "p": g("precipitation"),
                       "c": total_cloud(g("cloud_cover_low"),
                                        g("cloud_cover_mid"),
                                        g("cloud_cover_high"),
                                        g("cloud_cover")),
                       # [v6.9] LOG SER - svo endurspilun geti borid saman
                       # adrar samlagningar (t.d. an hárra skýja)
                       "cl": g("cloud_cover_low"), "cm": g("cloud_cover_mid"),
                       "ch": g("cloud_cover_high"),
                       # [v7.0] vindkvida - spad en aldrei sannreynt fyrr
                       "g": g("windgusts_10m"),
                       # [v7.1] thrystingur: sjavarmal og vid yfirbord likans
                       "pm": g("pressure_msl"), "ps": g("surface_pressure"),
                       # [v8.4] raki
                       "td": g("dew_point_2m"), "rh": g("relative_humidity_2m")}
                if any(v is not None for v in rec.values()):
                    models[m] = rec

        for k, src in extras.items():
            if not src or vt not in et[k]: continue
            j = et[k].index(vt)
            def ge(key, _src=src, _j=j):
                a = _src["hourly"].get(key, [])
                return a[_j] if _j < len(a) else None
            rec = {"t": ge("temperature"), "w": ge("windspeed"),
                   "d": ge("winddirection"),
                   "p": ge("precipitation"),
                   "c": total_cloud(ge("cloud_low"), ge("cloud_mid"),
                                    ge("cloud_high"), ge("cloud_cover")),
                   "cl": ge("cloud_low"), "cm": ge("cloud_mid"), "ch": ge("cloud_high"),
                   "g": ge("windgust"), "td": ge("dewpoint")}
            if any(v is not None for v in rec.values()):
                models[k] = rec

        if models:
            slot = arch.setdefault(vt, {}).setdefault(str(lead),
                                    {"issue": issue, "models": {}})
            slot["issue"] = issue
            slot["models"] = models
            # is_day fyrir thennan gildistima (ur fyrsta likani sem hefur hann)
            if fc and vt in ft:
                idx = ft.index(vt)
                a = fc["hourly"].get("is_day", [])
                if idx < len(a) and a[idx] is not None:
                    slot["is_day"] = a[idx]
                # Thrystithroun (hPa/klst yfir 3 klst) fyrir urkomureitinn.
                # Geymt VID UTGAFU svo stadfestingin viti hvada adstaedur
                # spain att vid - alveg eins og is_day.
                pa = _pmsl_series            # [v7.1] medaltal likana, rett lyklad
                if idx - 3 >= 0 and idx < len(pa) \
                   and pa[idx] is not None and pa[idx - 3] is not None:
                    slot["dp_h"] = round((pa[idx] - pa[idx - 3]) / 3.0, 3)
            if vt in FOEHN:                  # [v8.6]
                slot["fx"] = FOEHN[vt]
            n_new += 1

    # Hreinsa gamalt - stadfest eda utrunnid
    cutoff = fmt_t(now - timedelta(hours=ARCHIVE_KEEP_PAST))
    horizon = fmt_t(now + timedelta(hours=ARCHIVE_HORIZON + 2))
    before = len(arch)
    arch = {k: v for k, v in arch.items() if cutoff <= k <= horizon}

    save_json(path, arch)
    print(f"  Geymdi {n_new} spalengdir fyrir utgafu {issue}")
    print(f"  Safnid: {len(arch)} gildistimar (hreinsadi {before - len(arch)})")
    return arch

def archive_jolly(arch, fcast):
    """
    Skrair Jolly-spana i sama safn og medlimina, svo hun se stadfest
    med somu adferd. Thetta er kallad EFTIR make_forecast, thvi Jolly
    er ekki til fyrr en thyngdir og bias hafa verid notud.

    Vid skrum thad sem vid raunverulega birtum - ekki endurreiknad gildi.
    """
    if not fcast: return arch
    H = fcast["hourly"]
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    issue = fmt_t(now)
    n = 0
    for i, t in enumerate(H["time"]):
        lead = H["lead_hours"][i]
        if lead not in LEAD_BUCKETS: continue
        rec = {"t": H["temperature"][i], "w": H["windspeed"][i],
               "d": H["winddirection"][i],
               "p": H["precipitation"][i], "c": H["cloud_cover"][i],
               "g": H["windgust"][i],
               "pm": (H.get("pressure") or [None] * (i + 1))[i],
               # [v8.4] daggarmark, raki og urkomugerd Jolly
               "td": (H.get("dewpoint") or [None] * (i + 1))[i],
               "rh": (H.get("humidity") or [None] * (i + 1))[i],
               "pt": (H.get("ptype") or [None] * (i + 1))[i]}
        # is_day er skilyrding - geymt a gildistima svo stadfesting viti thad
        arch.setdefault(t, {}).setdefault(str(lead), {}) \
            ["is_day"] = H["is_day"][i]
        if not any(v is not None for v in rec.values()): continue
        slot = arch.setdefault(t, {}).setdefault(str(lead),
                                                {"issue": issue, "models": {}})
        slot.setdefault("models", {})[JOLLY_KEY] = rec
        # [v5.1] Geyma REITINN sem thyngdir/bias voru RAUNVERULEGA valin
        # ut fra (spad att), svo stadfesting sanni Jolly a moti rettum
        # forsendum i stad thess ad endurreikna reit ur maeldri att.
        c = H.get("cell", [])
        if i < len(c) and c[i]:
            slot["cell"] = c[i]
        # [v5.2] DYPRI lagfaering: geyma SJALFAR THYNGDIRNAR sem voru
        # notadar thessa klukkustund. weights_cell er EMA sem uppfaerist
        # i HVERRI keyrslu (CELLW_LR=0.10) - jafnvel med rettum REIT
        # (v5.1) geta THYNGDIRNAR INNAN hans hafa breyst milli utgafu og
        # stadfestingar, thvi train-skrefid keyrir a milli. Med thvi ad
        # geyma NAKVAEMU thyngdirnar sjalfar lokast thetta gap alveg -
        # samanburdur vid stadfestingu notar SAMA reikning og Jolly gerdi.
        uw = H.get("used_weights", [])
        if i < len(uw) and uw[i]:
            slot["weights"] = uw[i]
        # [v6.4] restbias(hiti) sem var BEITT vid utgafu - svo restbias
        # geti laert af villu blondunnar sjalfrar (opin lykkja, engin tof).
        rbh = H.get("rb_hiti", [])
        if i < len(rbh) and rbh[i] is not None:
            slot["rb"] = rbh[i]
        ncs = H.get("nc_sky", [])
        if i < len(ncs) and ncs[i] is not None:
            slot["ncs"] = ncs[i]
        n += 1
    save_json(DATA_DIR / "forecast_archive.json", arch)
    print(f"  Jolly skrad i safnid: {n} spalengdir")
    return arch


# --- 5. STADFESTA OG THJALFA ----------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [LIKAN]  LIKANSKRAIN - UPPBYGGING, HLEDSLA, HREINSANIR
#  jolly_model.json: bias, thyngdir, cell_mae, skill. Einskiptis-hreinsanir.
# ═══════════════════════════════════════════════════════════════════════

def empty_bias():
    return {"hiti": 0.0, "vindur": 0.0, "att": 0.0,
            "sky": 0.0, "urkoma_scale": 1.0}

def empty_cond():
    """Skilyrt bias-safn: {reitur: {breyta: {sum, n}}}."""
    return {}

def init_model():
    return {
        "version": JOLLY_VERSION,
        "created": datetime.now(timezone.utc).isoformat(),
        "runs": 0,
        "verified_pairs": 0,
        "lead_buckets": LEAD_BUCKETS,
        # bias[likan][spalengd] = {hiti, vindur, sky, urkoma_scale}
        "bias": {m: {str(b): empty_bias() for b in LEAD_BUCKETS} for m in ALL_KEYS},
        # weights[breyta][spalengd][likan]
        "weights": {v: {str(b): {m: 1.0 / len(ALL_KEYS) for m in ALL_KEYS}
                        for b in LEAD_BUCKETS} for v in WEIGHT_VARS},
        # lead_mae[spalengd][likan] = {hiti, vindur, sky, n}
        "lead_mae": {str(b): {} for b in LEAD_BUCKETS},
        # skill[breyta][spalengd] = {jolly_mae, best_model, best_mae, skill}
        "skill": {v: {} for v in WEIGHT_VARS},
        # Restleidretting a Jolly sjalfri - jolly_bias[spalengd]
        "jolly_bias": {str(b): empty_bias() for b in LEAD_BUCKETS},
        # Skilyrt bias: cond_bias[likan][spalengd][reitur][breyta]={sum,n}
        "cond_bias": {},
        # cloud_map[likan][spalengd][flokkur] = {n, fc_sum, obs_sum}
        "cloud_map": {},
        "cloud_confusion": {},
        "verify_history": [],
        "last_updated": None,
    }

def migrate_model(old):
    """Faerir flott bias ur v1.x yfir i spalengdaskipt bias v2.0."""
    new = init_model()
    new["created"] = old.get("created", new["created"])
    new["runs"]    = old.get("training_days", 0)
    old_bias = old.get("biases", {})
    seeded = 0
    for m in ALL_KEYS:
        ob = old_bias.get(m)
        if not ob: continue
        for b in LEAD_BUCKETS:
            new["bias"][m][str(b)] = {
                "hiti":  float(ob.get("hiti", 0.0)),
                "vindur": float(ob.get("vindur", 0.0)),
                "sky":   float(ob.get("sky", 0.0)),
                "urkoma_scale": float(ob.get("urkoma_scale", 1.0)),
            }
        seeded += 1
    ow = old.get("weights", {}) or {}
    # Verja gegn skemmdri eda tomri skra
    ow = {k: v for k, v in ow.items()
          if isinstance(v, (int, float)) and v > 0}
    if ow:
        tot = sum(ow.values())
        if tot > 0:
            seed = {m: round(ow.get(m, 0.0) / tot, 4) for m in ALL_KEYS}
            for v in WEIGHT_VARS:
                for b in LEAD_BUCKETS:
                    new["weights"][v][str(b)] = dict(seed)
    new["migrated_from"] = old.get("version", "1.x")
    print(f"  Faerdi {seeded} likon ur v{new['migrated_from']} - "
          f"bias notad sem upphafsgildi fyrir allar spalengdir")
    return new

def load_model():
    path = DATA_DIR / "jolly_model.json"
    raw  = load_json(path, None)
    if raw is None:
        print(f"  Nytt likan v{JOLLY_VERSION}")
        return init_model()
    # [v4.9 LAGFAERT] ADUR var thessi bloklk gaett a bak vid
    # `version.startswith("2.") or startswith("3.")`. Utgafan er nu 4.x,
    # svo su gaett var DAUD - eldri hreinsanir hofdu thegar keyrt medan
    # utgafan var enn 2.x/3.x, en HVER NY hreinsun sem baettist vid eftir
    # ad utgafan for i 4.x GAT ALDREI KEYRT. Hvert flagg ver sig sjalft
    # (if not raw.get(flag)) svo utgafugaettin var ovarleg OG ohaefileg -
    # fjarlaegd svo framtida hreinsanir keyri afram an thess ad muna eftir
    # thessu.
    if True:
        # EINSKIPTIS-HREINSUN v3.0: gamla Jolly-maelingin i lead_mae er
        # menguð af spam fra thvi likanid var hálflaert (safnaðist fra
        # keyrslu 1). Medlimir eru endurmetnir jafnodum en gamla Jolly-
        # spain er fost i safninu. Vid nullstillum Jolly-MAE OG skill einu
        # sinni svo their byggist upp hreint fra v3.0 og skill endurspegli
        # NUVERANDI utgafu, ekki 333 keyrslna sogu.
        # v3.5: jolly_bias var blasid upp af tvofoldu leidrettingunni
        # (sky +9.5, vind -1.47 og VAXANDI). Nullstillum thad einu sinni
        # svo thad byggist upp rett med lagfaerdu matinu. Medlima-bias og
        # thyngdir halda ser - their voru aldrei mengadir.
        # v3.7: ALLUR skyjalaerdomur var byggdur a 24 klst gamalli METAR-
        # maelingu. Bias, skyjakort og fall-einkunn a skyi eru thvi mengud.
        # Nullstillum SKY-hlutann einu sinni - hiti/vindur/att halda ser
        # thvi their laera af vedur.is sem var alltaf rett.
        if not raw.get("v37_sky_reset"):
            for m in ALL_KEYS:
                b = raw.get("bias", {}).get(m)
                if isinstance(b, dict):
                    for bs in list(b.keys()):
                        if isinstance(b[bs], dict) and "sky" in b[bs]:
                            b[bs]["sky"] = 0.0
                cb = raw.get("cond_bias", {}).get(m, {})
                for bs, cells in (cb or {}).items():
                    for cell, vars_ in (cells or {}).items():
                        if isinstance(vars_, dict) and "sky" in vars_:
                            vars_["sky"] = {"sum": 0.0, "n": 0}
            raw["cloud_map"] = {}
            raw["cloud_confusion"] = {}
            raw.setdefault("failed", {})["sky"] = {}
            for b in LEAD_BUCKETS:
                jb = raw.get("jolly_bias", {}).get(str(b))
                if isinstance(jb, dict):
                    jb["sky"] = 0.0
                lm = raw.get("lead_mae", {}).get(str(b), {})
                for m, st in (lm or {}).items():
                    if isinstance(st, dict) and "sky" in st:
                        st["sky"] = None
            raw["skill"]["sky"] = {}
            raw["v37_sky_reset"] = True
            print("  HREINSUN v3.7: skyjalaerdomur nullstilltur (var byggdur")
            print("  a 24 klst gamalli METAR-maelingu). Hiti/vindur halda ser.")

        if not raw.get("v35_jolly_bias_reset"):
            raw["jolly_bias"] = {str(b): empty_bias() for b in LEAD_BUCKETS}
            for b in LEAD_BUCKETS:
                lm = raw.get("lead_mae", {}).get(str(b), {})
                if JOLLY_KEY in lm:
                    del lm[JOLLY_KEY]
            raw["skill"] = {v: {} for v in WEIGHT_VARS}
            raw["v35_jolly_bias_reset"] = True
            print("  HREINSUN v3.5: jolly_bias nullstillt (var mengad af")
            print("  tvofaldri leidrettingu). Medlimir og thyngdir halda ser.")

        # v4.9: HREINSUN A SKILL-SOGUNNI, EKKERT ANNAD.
        #
        # Fra 4.1 til 4.6 gengu THRJAR villur i rod (hrun sem gerdi 4.1-4.4
        # dauda, sky-maelingarvilla i krufningu/sannleiksmaeli, HARMONIE-
        # textavilla). Skill-EMA-id (thad sem birtist i "Jolly ... a moti
        # besta likani") hefur verid ad melta thessa mengun i marga daga.
        #
        # ATH: THETTA SNERTIR ADEINS skill{} og lead_mae[...][jolly].
        # Medlima-bias, thyngdir, reit-thyngdir, cloud_map og OLL hraagogn
        # (langtimasafn, truth.json) eru ALGJORLEGA OSNERT - beir eru thad
        # sem raedur spanni, ekki skill-taflan. Spain a morgun verdur eins
        # OG AN thessarar hreinsunar - adeins talan sem BIRTIST breytist.
        # [v5.9] EINSKIPTIS-HREINSUN: jolly_bias(hiti) VID 24 OG 48 KLST.
        #
        # Fra thvi v5.6 kveikti a member_bias(hiti) vid thessar spalengdir
        # (grunur um tvofalda leidrettingu, sja APPLY_MEMBER_BIAS ad ofan),
        # hefur restbias haft NOKKRAR keyrslur til ad laera RANGA (of stora)
        # leidrettingu sem tok ekki tillit til ad member_bias var einnig
        # ad leidretta somu skekkju. Frekar en ad bida marga daga eftir ad
        # EMA vindi hott ofan af thessu SJALFT (LR er lagt af asettu radi),
        # nullstillum vid jolly_bias(hiti) EINGONGU vid 24/48klst - hun
        # laerir ser fra grunni undir hreinu (member_bias-lausu) astandi.
        #
        # ATH: ADEINS hiti vid 24/48klst - ekkert annad snert. Vindur/att/
        # sky halda ollu sinu, hiti vid 1-12klst haldast oskert lika.
        if not raw.get("v59_hiti_2448_reset"):
            for _b in ("24", "48"):
                _jb = raw.get("jolly_bias", {}).get(_b)
                if _jb is not None:
                    _jb["hiti"] = 0.0
            raw["v59_hiti_2448_reset"] = True
            print("  HREINSUN v5.9: jolly_bias(hiti) vid 24/48klst")
            print("  nullstillt - grunur um tvofalda leidrettingu eftir")
            print("  ad member_bias(hiti) var kveikt thar i v5.6.")

        # [v6.3] SAMA HREINSUN AFTUR, I SOMU UTGAFU OG member_bias(hiti)
        # er endurvirkjud vid 24/48klst (sja APPLY_MEMBER_BIAS ad ofan).
        # Thetta er lykilmunurinn fra v5.6: nu er ENGINN GLUGGI thar sem
        # restbias getur lært RANGA (of stora) leidrettingu miðada vid
        # oleidretta medlimi, thvi buid er ad kveikja a skilyrta biasinu
        # A SAMA AUGNABLIKI og restbias er nullstillt - bædi i thessari
        # somu keyrslu, ekki tveimur aðskildum utgafum með bil a milli.
        if not raw.get("v63_hiti_2448_reset"):
            for _b in ("24", "48"):
                _jb = raw.get("jolly_bias", {}).get(_b)
                if _jb is not None:
                    _jb["hiti"] = 0.0
            raw["v63_hiti_2448_reset"] = True
            print("  HREINSUN v6.3: jolly_bias(hiti) vid 24/48klst")
            print("  nullstillt AFTUR, samtimis og member_bias(hiti) er")
            print("  endurvirkjud thar - ENGINN gluggi fyrir tvofeldingu")
            print("  thetta sinn, ólíkt v5.6.")

        # [v6.4] Restbias(hiti) vid 12/24/48klst var SVEIFLULEIF ur lokudu
        # lykkjunni (hermun: +/-4 vid 24/48klst). Ny opin regla bidur eftir
        # faerslum med geymdu rb (<= 48 klst) - an nullstillingar myndi
        # -3.85 standa a spanni alla thá bid. 1-6klst satu rett, haldast.
        if not raw.get("v64_rb_openloop_reset"):
            for _b in ("12", "24", "48"):
                _jb = raw.get("jolly_bias", {}).get(_b)
                if _jb is not None:
                    _jb["hiti"] = 0.0
            raw["v64_rb_openloop_reset"] = True
            print("  HREINSUN v6.4: jolly_bias(hiti) vid 12/24/48klst")
            print("  nullstillt - sveifluleif ur lokadri lykkju med tof.")

        if not raw.get("v49_skill_reset"):
            for b in LEAD_BUCKETS:
                lm = raw.get("lead_mae", {}).get(str(b), {})
                if JOLLY_KEY in lm:
                    del lm[JOLLY_KEY]
            raw["skill"] = {v: {} for v in WEIGHT_VARS}
            raw["v49_skill_reset"] = True
            print("  HREINSUN v4.9: Jolly-skill nullstillt (EMA-id bar enn")
            print("  menguna fra hruni+skyjavillum 4.1-4.6). Medlimir,")
            print("  thyngdir og oll hraagogn eru OSNERT - spain breytist EKKI.")

        if not raw.get("v30_reset_done"):
            for b in LEAD_BUCKETS:
                lm = raw.get("lead_mae", {}).get(str(b), {})
                if JOLLY_KEY in lm:
                    del lm[JOLLY_KEY]
            raw["skill"] = {v: {} for v in WEIGHT_VARS}
            raw["jolly_bias"] = {str(b): empty_bias() for b in LEAD_BUCKETS}
            raw["v30_reset_done"] = True
            print("  EINSKIPTIS-HREINSUN: Jolly-MAE og skill nullstillt")
            print("  (byggist upp hreint - fyrstu skill-tolur eftir ~2 daga)")

        for m in ALL_KEYS:
            raw.setdefault("bias", {}).setdefault(m, {})
            for b in LEAD_BUCKETS:
                raw["bias"][m].setdefault(str(b), empty_bias())
                # 'att' er nytt i v2.6 - eldri skrar hafa thad ekki
                raw["bias"][m][str(b)].setdefault("att", 0.0)
        for b in LEAD_BUCKETS:
            raw.setdefault("jolly_bias", {}).setdefault(str(b), empty_bias())
            raw["jolly_bias"][str(b)].setdefault("att", 0.0)
        raw.setdefault("cond_bias", {})

        # Uppfaersla ur v2.0-2.2: thyngdir voru weights[spalengd][likan],
        # reiknadar EINGONGU ur hitaskekkju og notadar a allar breytur.
        # Nu eru thaer weights[breyta][spalengd][likan]. Vid afritum gomlu
        # rodunina yfir a allar breytur sem upphafsgildi og hver breyta
        # ferist sidan i sina att jafnodum og hun er stadfest.
        w = raw.get("weights", {})
        flat = bool(w) and not any(v in w for v in WEIGHT_VARS)
        if flat:
            raw["weights"] = {v: {b: dict(w.get(b, {})) for b in w}
                              for v in WEIGHT_VARS}
            print("  Uppfaerdi thyngdir: flatar -> ser fyrir hverja breytu")

        for v in WEIGHT_VARS:
            raw.setdefault("weights", {}).setdefault(v, {})
            for b in LEAD_BUCKETS:
                raw["weights"][v].setdefault(
                    str(b), {m: 1.0 / len(ALL_KEYS) for m in ALL_KEYS})
                for m in ALL_KEYS:
                    raw["weights"][v][str(b)].setdefault(m, 0.0)

        sk = raw.get("skill", {})
        if sk and not any(v in sk for v in WEIGHT_VARS):
            raw["skill"] = {"hiti": sk}       # gamla skill var hitabundid
        for v in WEIGHT_VARS:
            raw.setdefault("skill", {}).setdefault(v, {})

        for b in LEAD_BUCKETS:
            raw.setdefault("lead_mae", {}).setdefault(str(b), {})

        print(f"  Hladid v2.x - {raw.get('runs',0)} keyrslur, "
              f"{raw.get('verified_pairs',0)} stadfest por")
        return raw
    return migrate_model(raw)

# ═══════════════════════════════════════════════════════════════════════
#  [REITIR]  REITIR - VINDATT x DAGUR/NOTT x THRYSTITHROUN
#  Skilgreining a thvi hvada adstaedur vid laerum ser fyrir.
# ═══════════════════════════════════════════════════════════════════════

VAR_MAP = [("hiti", "t", "temperature"),
           ("vindur", "w", "windspeed"),
           ("att", "d", "winddirection"),
           ("urkoma", "p", "precipitation"),
           ("sky", "c", "cloud_cover")]

# Breytur sem eru horn - tharfnast hringlaga reiknings
ANGLE_VARS = {"att"}

# --- DAGLEGAR TIMARAUFIR -------------------------------------------------
# Somu timasetningar og Vedurstofan notar i sinni dagaspa. 00:00 tilheyrir
# nottinni SEM LYKUR deginum, thad er midnaetti naesta dags - thess vegna
# synir hun tungl thegar hinar thrjar syna dagsbirtu.
DAY_SLOTS = ["06", "12", "18", "00"]

# --- SKILYRT BIAS --------------------------------------------------------
# Bias er ekki fast - i Egilsstadadal er hitaskekkjan hád vindatt (fohn af
# vestri gefur hlyrra, nordanatt kaldara) og degi/nott (kaldaloftspollun).
# Ein tala finnur medaltalid, sem er rangt fyrir baðar adstaedur.
#
# Vid skiptum i reiti: 4 vindattarfjordungar x 2 (dagur/nott). Hver reitur
# laerir sitt bias EN fellur aftur a almenna bias-id thegar hann er thunnur,
# annars verdur skilyrt bias onakvaemara en oskilyrt. Thetta er "shrinkage":
#   b_reitur = (n/(n+K)) * b_maelt + (K/(n+K)) * b_almennt
# K er hversu morg por tharf adur en reiturinn er treyst ad fullu.
COND_SHRINK_K = 10          # helmingstraust vid 10 por
COND_MIN_N    = 3           # undir thessu: nota adeins almenna bias

def wind_sector(deg):
    """Vindattarfjordungur: 0=N, 1=A, 2=S, 3=V. None ef vantar."""
    if deg is None: return None
    return int(((deg + 45.0) % 360.0) // 90.0)

SECTOR_NAME = {0: "N", 1: "A", 2: "S", 3: "V"}

def cond_key(wd_ob, is_day):
    """Reitlykill: t.d. 'V-dagur'. None ef vindatt vantar."""
    sec = wind_sector(wd_ob)
    if sec is None: return None
    return f"{SECTOR_NAME[sec]}-{'dagur' if is_day else 'nott'}"

# --- THRYSTITHROUN ------------------------------------------------------
# Urkoma raest af synoptiskri thvingun, ekki af solarhringssveiflu. Fallandi
# thrystingur = laegd ad naalgast = urkoma likleg. Haekkandi = ad letta til.
# Thess vegna notum vid ANNAN reit fyrir urkomu: att x thrystithroun,
# i stad att x dagur/nott. Thad er tharfara og heldur reitum faum (12).
PRESS_FALL = -0.7      # hPa/klst - markalina fyrir "fallandi"
PRESS_RISE =  0.7      # hPa/klst - markalina fyrir "haekkandi"

def press_trend(dp_per_h):
    """'fall', 'jafn' eda 'ris' ut fra thrystibreytingu i hPa/klst."""
    if dp_per_h is None: return "jafn"
    if dp_per_h <= PRESS_FALL: return "fall"
    if dp_per_h >= PRESS_RISE: return "ris"
    return "jafn"

def cond_key_precip(wd_ob, dp_per_h):
    """Reitlykill fyrir URKOMU: t.d. 'S-fall'. Att x thrystithroun."""
    sec = wind_sector(wd_ob)
    if sec is None: return None
    return f"{SECTOR_NAME[sec]}-{press_trend(dp_per_h)}"

# ═══════════════════════════════════════════════════════════════════════
#  [LANGTIMASAFN]  LANGTIMASAFN (CSV)
#  docs/data/verify/YYYY-MM.csv - aldrei hreinsad. Grunnur arstidanams.
# ═══════════════════════════════════════════════════════════════════════

def append_verify_rows(rows):
    """
    Skrifar stadfest por i manadarskipta CSV. Vidbotarskrif eingongu -
    thessi gogn eru aldrei hreinsud.

    Hver rod er eitt (gildistimi, spalengd, gjafi) med ollum fjorum
    breytum og skilyrdingarbreytum (manudur, klukkustund, athugud vindatt),
    svo arstidabundin og attabundin greining se moguleg sidar.
    """
    if not rows:
        return 0
    VERIFY_DIR.mkdir(parents=True, exist_ok=True)
    by_month = {}
    for r in rows:
        by_month.setdefault(r["valid_time"][:7], []).append(r)

    total = 0
    for month, rs in by_month.items():
        path = VERIFY_DIR / f"{month}.csv"
        exists = path.exists()
        # [v6.9] Eldri skra med faerri dalkum: baeta tomum dalkum aftan vid
        # hverja linu svo haus og linur passi (gomlu dalkarnir eru forskeyti)
        if exists:
            try:
                with open(path) as f:
                    _lines = f.read().splitlines()
                _hdr = _lines[0].split(",") if _lines else []
                if _hdr and _hdr != VERIFY_COLS and VERIFY_COLS[:len(_hdr)] == _hdr:
                    _pad = "," * (len(VERIFY_COLS) - len(_hdr))
                    with open(path, "w") as f:
                        f.write(",".join(VERIFY_COLS) + "\n")
                        for _l in _lines[1:]:
                            if _l: f.write(_l + _pad + "\n")
                    print(f"  Langtimasafn {path.name}: haus uppfaerdur "
                          f"({len(_hdr)} -> {len(VERIFY_COLS)} dalkar)")
            except Exception as _e:
                print(f"  (hausuppfaersla {path.name}: {_e})")
        # Forðast tvitekningu ef keyrsla er endurtekin
        seen = set()
        if exists:
            try:
                with open(path) as f:
                    next(f, None)
                    for line in f:
                        p3 = line.split(",")[:3]
                        if len(p3) == 3:
                            seen.add(tuple(p3))
            except Exception:
                seen = set()
        with open(path, "a") as f:
            if not exists:
                f.write(",".join(VERIFY_COLS) + "\n")
            for r in rs:
                key = (r["valid_time"], str(r["lead"]), r["src"])
                if key in seen:
                    continue
                seen.add(key)
                f.write(",".join(
                    "" if r.get(c) is None else str(r.get(c))
                    for c in VERIFY_COLS) + "\n")
                total += 1
    return total


def verify_dataset_stats():
    """Yfirlit yfir langtimasafnid - hversu langt back og hve morg por."""
    if not VERIFY_DIR.exists():
        return {"months": 0, "rows": 0, "first": None, "last": None}
    files = sorted(VERIFY_DIR.glob("*.csv"))
    rows = 0
    for f in files:
        try:
            with open(f) as fh:
                rows += max(0, sum(1 for _ in fh) - 1)
        except Exception:
            pass
    return {"months": len(files), "rows": rows,
            "first": files[0].stem if files else None,
            "last":  files[-1].stem if files else None}



# ══════════════════════════════════════════════════════════════════════
#  SANNLEIKSMAELIR - hlaupandi 24 klst gluggi
#
#  Skill-taflan hefur logid thrisvar: framsyniskekkja (v1.x), mengud saga
#  (blindu dagarnir), og tvofold leidretting (v3.4). I hvert sinn tok
#  marga daga ad finna thad, thvi EMA-id man gamla sogu og hreinsun
#  skekkir thad.
#
#  Thessi maelir er ODYR OG OBLEKKJANLEGUR:
#    - HRAAR tolur: spa vs maeling, engin bias-leidretting i matinu
#    - ENGIN EMA: einfalt medaltal yfir sidustu 24 klst
#    - Gluggi hreinsast sjalfur, svo gomul saga getur ekki mengad
#    - Sami utreikningur fyrir Jolly OG medlimi - jafn samanburdur
#
#  Ef thessi maelir og skill-taflan segja olika hluti, tha er skill-taflan
#  brotin - EKKI hinn.
# ══════════════════════════════════════════════════════════════════════
# ═══════════════════════════════════════════════════════════════════════
#  [SANNLEIKUR]  SANNLEIKSMAELIR
#  Hlaupandi 24 klst gluggi a HRAUM tolum. Oblekkjanlegur - engin EMA,
#  engin gomul saga. Inniheldur THRIHYRNINGSVORNINA.
# ═══════════════════════════════════════════════════════════════════════

TRUTH_WINDOW_H = 24
TRUTH_LEAD     = "1"        # maelum stystu spalengd - thad sem notandinn ser

def truth_update(rows_in, model=None):
    """
    Vistar por i hlaupandi glugga MED REIT (vindatt x dagur/nott).

    Leidrett gildi er reiknad med NAKVAEMLEGA sama falli og spain notar
    (member_bias -> cond_bias_value med shrinkage). Adur var notad almennt
    bias sem er EKKI thad sama - tha var samanburdurinn skakkur.

    Med thvi verdur thrihyrningsojafnan gild villuvorn:
      skekkja blondu <= vegid medaltal skekkju medlima, ALLTAF.
    Ef hun brotnar er eitthvad ad - engin undantekning til.
    """
    path = DATA_DIR / "truth.json"
    store = load_json(path, {"rows": []})
    now = datetime.now(timezone.utc)
    stamp = fmt_t(now)
    bs = TRUTH_LEAD

    def _corr(m, var, fc, cell):
        """NAKVAEMLEGA sama leidretting og spain notar."""
        if m == JOLLY_KEY or not model:
            return fc                      # Jolly er thegar leidrett
        v = corrected_member(model, m, bs, cell, var, fc)
        return fc if v is None else v

    for r in rows_in:
        m, var, ob, fc, cell = r["m"], r["v"], r["ob"], r["fc"], r.get("cell")
        if ob is None or fc is None:
            continue
        row = {"t": stamp, "m": m, "v": var,
               "ob": round(ob, 2), "fc": round(fc, 2),
               "fcc": round(_corr(m, var, fc, cell), 2),
               "c": cell or "?"}
        # [v5.2] w_issue = thyngd thessa gjafa EINS OG HUN VAR VID UTGAFU
        # spar (geymd i forecast_archive.json slot["weights"]). Vistad her
        # svo throhyrningsvornin geti notad NAKVAEMU somu thyngd og Jolly
        # notadi, i stad thess ad endurreikna ur current model-stodu sem
        # hefur thegar breyst vegna EMA-uppfaerslu milli utgafu og stadfestingar.
        if r.get("w_issue") is not None:
            row["wi"] = round(r["w_issue"], 4)
        store["rows"].append(row)

    cutoff = now - timedelta(hours=TRUTH_WINDOW_H)
    kept = []
    for r in store["rows"]:
        try:
            if parse_t(r["t"]) >= cutoff:
                kept.append(r)
        except Exception:
            pass
    store["rows"] = kept[-20000:]
    save_json(path, store)

    def _err(v, a, b):
        return abs(ang_diff(a, b)) if v == "att" else abs(a - b)

    # Heildartafla OG sundurlidun eftir reit
    acc, by_cell = {}, {}
    for r in store["rows"]:
        e_raw = _err(r["v"], r["fc"], r["ob"])
        e_cor = _err(r["v"], r.get("fcc", r["fc"]), r["ob"])
        a = acc.setdefault((r["m"], r["v"]), [0.0, 0.0, 0])
        a[0] += e_raw; a[1] += e_cor; a[2] += 1
        k = (r.get("c", "?"), r["m"], r["v"])
        b = by_cell.setdefault(k, [0.0, 0])
        b[0] += e_cor; b[1] += 1
    tbl = {k: (v[0] / v[2], v[1] / v[2], v[2])
           for k, v in acc.items() if v[2] > 0}
    cells = {k: (v[0] / v[1], v[1]) for k, v in by_cell.items() if v[1] > 0}
    globals()["_TRUTH_CELLS"] = cells
    globals()["_TRUTH_ROWS"] = store["rows"]   # fyrir thrihyrningsvornina
    return tbl

def truth_print(tbl):
    """
    Sannleikstafla + sundurlidun eftir reit (vindatt x dagur/nott)
    + THRIHYRNINGSVORN sem gripur omoguleg gildi sjalfkrafa.
    """
    if not tbl:
        return
    VARS = ("hiti", "vindur", "att", "sky")
    print(f"SANNLEIKSMAELIR (hraar tolur, sidustu {TRUTH_WINDOW_H} klst, "
          f"@{TRUTH_LEAD}klst)")
    print("  gjafi        " + "".join(f"{v:>9}" for v in VARS)
          + "   (leidrett eins og spain gerir)")
    n_show = 0
    for m in list(ALL_KEYS) + [JOLLY_KEY]:
        cells, corr, n_max = [], [], 0
        for var in VARS:
            e = tbl.get((m, var))
            if e:
                cells.append(f"{e[0]:>9.2f}")
                corr.append(f"{e[1]:.2f}")
                n_max = max(n_max, e[2])
            else:
                cells.append(f"{'-':>9}"); corr.append("-")
        if n_max == 0:
            continue
        if m == JOLLY_KEY:
            print("  " + "-" * 46)
        nafn = "JOLLY" if m == JOLLY_KEY else m
        print(f"  {nafn:12}" + "".join(cells) + "   (" + " ".join(corr) + ")")
        n_show = max(n_show, n_max)
    print(f"  n = {n_show} por")

    # Domar + THRIHYRNINGSVORN
    for var in VARS:
        j = tbl.get((JOLLY_KEY, var))
        raw = [tbl[(m, var)][0] for m in ALL_KEYS if (m, var) in tbl]
        cor = [tbl[(m, var)][1] for m in ALL_KEYS if (m, var) in tbl]
        if not j or not cor:
            continue
        r_avg, c_avg, c_best = sum(raw)/len(raw), sum(cor)/len(cor), min(cor)
        f = lambda a: (a - j[0]) / a * 100 if a else 0.0
        print(f"    {var:7} Jolly {j[0]:6.2f} | hrair {r_avg:6.2f} "
              f"({f(r_avg):+.0f}%) | leidrettir {c_avg:6.2f} ({f(c_avg):+.0f}%) "
              f"| besti {c_best:6.2f} ({f(c_best):+.0f}%)")
        # THRIHYRNINGSVORN. Ojafnan |sum w*f - o| <= sum w*|f - o| gildir
        # fyrir SOMU thyngdir - svo vid verdum ad nota RAUNVERULEGAR
        # thyngdir Jolly UR HVERJUM REIT, ekki ovegid medaltal.
        #
        # [v4.9 LAGFAERT] Fra v4.1 notar spain STUNDUM reit-thyngdir
        # (weights_cell) i stad almennu thyngdanna, thegar reitur hefur
        # nog gogn (WGT() i make_forecast). Fyrri utgafa vornarinnar bar
        # alltaf saman vid ALMENNU thyngdirnar - ef spain notadi reit-
        # thyngd fyrir eitthvert PAR i glugganum var samanburdurinn ekki
        # lengur gildur ojafna, og vornin gat hropad ad osekju - NAKVAEMLEGA
        # sama tegund villu og vid fundum i sky-krufningunni adur.
        #
        # Nu reiknum vid VEGID MEDALTAL PER ROD med SOMU WGT()-adferd og
        # spain notar - reitur hverrar radar rædur hvada thyngd er beitt.
        # [v5.2 - DYPRI LAGFAERING]
        # v5.1 lagadi HVADA REIT er notadur (spad vs maeld att). En INNAN
        # reits breytast thyngdirnar sjalfar EMA-vegis i HVERRI keyrslu
        # (CELLW_LR=0.10) - milli utgafu spar og stadfestingar keyrir
        # train-skrefid a.m.k. einu sinni. Thvi hoggur endurreiknud thyngd
        # UR CURRENT model EKKI vid thyngdina sem Jolly RAUNVERULEGA notadi.
        #
        # LOKALAUSN: hver rod i truth.json geymir NU "wi" - thyngdina EINS
        # OG HUN VAR VID UTGAFU (geymd alla leid fra make_forecast gegnum
        # forecast_archive.json). Notum hana beint thegar hun er til =
        # FULLKOMLEGA nakvaemur samanburdur, EKKERT tímamisraemi eftir.
        #
        # Fyrir eldri radir (fyrir v5.2, ekkert "wi") follum vid a
        # reit-uppflettingu ur CURRENT model - eins og v4.9/v5.1 gerdu.
        # Thetta sjalfhreinsast a ~1 solarhring thegar glugginn endurnyjast.
        mdl = globals().get("_TRUTH_MODEL")

        def _fallback_w(m, cellname):
            if not mdl: return 0.0
            wc = ((mdl.get("weights_cell", {}).get(var, {})
                       .get(TRUTH_LEAD, {}) or {}).get(cellname) or {})
            if m in wc:
                return wc[m]
            return (mdl.get("weights", {}).get(var, {})
                        .get(TRUTH_LEAD, {}) or {}).get(m, 0.0)

        wsum, acc_w, n_rows, n_exact = 0.0, 0.0, 0, 0
        for r in globals().get("_TRUTH_ROWS", []):
            if r["v"] != var or r["m"] == JOLLY_KEY:
                continue
            if r.get("wi") is not None:
                w = r["wi"]; n_exact += 1
            else:
                w = _fallback_w(r["m"], r.get("c", "?"))
            e = abs(ang_diff(r.get("fcc", r["fc"]), r["ob"])) if var == "att" \
                else abs(r.get("fcc", r["fc"]) - r["ob"])
            wsum += w; acc_w += w * e; n_rows += 1
        if wsum > 0:
            w_avg = acc_w / wsum
            tag = f"n={n_rows}, {n_exact} nakvaem" if n_exact else f"n={n_rows}, allt varaleid"
            # [v9.6] vindatt undanskilin: hringmedaltal hlytur ekki ojofnunni
            if var != "att" and j[0] > w_avg * 1.02:      # 2% svigrum fyrir namundun
                print(f"      OMOGULEGT: Jolly ({j[0]:.2f}) > VEGID "
                      f"medaltal medlima ({w_avg:.2f}, {tag}).")
                print(f"      Thrihyrningsojafnan brotin - blondun eda "
                      f"vistun er rong.")
                warn(f"THRIHYRNINGSVORN brotin a {var}: Jolly {j[0]:.2f} "
                     f"> vegid medaltal {w_avg:.2f}", alvarlegt=True)

    # Sundurlidun eftir reit - thar sem nakvaemnin raunverulega byr
    cells = globals().get("_TRUTH_CELLS") or {}
    if cells:
        reitir = sorted({k[0] for k in cells if k[0] != "?"})
        if reitir:
            print("  EFTIR REIT (leidrett MAE, vindatt x dagur/nott):")
            print("    reitur      " + "".join(f"{v:>9}" for v in VARS) + "     n")
            for rt in reitir:
                row, nmax = [], 0
                for var in VARS:
                    e = cells.get((rt, JOLLY_KEY, var))
                    if e:
                        row.append(f"{e[0]:>9.2f}"); nmax = max(nmax, e[1])
                    else:
                        row.append(f"{'-':>9}")
                if nmax:
                    print(f"    {rt:12}" + "".join(row) + f"{nmax:>6}")

# ═══════════════════════════════════════════════════════════════════════
#  [STADFESTING]  STADFESTING OG NAM  <-- STAERSTI KAFLINN
#  Ber spar saman vid maelingar, laerir bias + thyngdir + reit-thyngdir,
#  reiknar skill, keyrir fall-einkunn og krufningu.
# ═══════════════════════════════════════════════════════════════════════

def verify_and_train(arch, obs_history, model):
    """
    Ber geymdar spar saman vid raunverulegar maelingar og laerir bias
    ser fyrir hverja spalengd. Thetta er eiginleg spastadfesting.
    """
    print("STADFESTING:")
    obs_by_t = {o["time"]: o for o in obs_history}

    def _hum_obs(o):
        """[v8.4] (daggarmark, rakastig, votlukuluhiti) maelt. Stod 4271
        (aukastafir) fyrst; annars METAR-daggarmark."""
        t, rh, td = o.get("temperature"), o.get("humidity"), o.get("dewpoint")
        try:
            if t is not None and rh is not None and rh > 0:
                g = math.log(min(rh, 100.0) / 100.0) + 17.62 * t / (243.12 + t)
                td = 243.12 * g / (17.62 - g)
            elif t is not None and td is not None:
                rh = 100.0 * _esat(min(td, t)) / _esat(t)
            tw = wet_bulb(t, td=td) if (t is not None and td is not None) else None
            r = lambda x, n=1: round(x, n) if x is not None else None
            return r(td), r(rh, 0), r(tw)
        except Exception:
            return None, None, None

    def _dp_obs(vt):
        """[v7.1] Mæld þrýstingsþróun (hPa/klst) síðustu 3 klst við gildistíma."""
        try:
            a = obs_by_t.get(vt, {}).get("pressure")
            b = obs_by_t.get(fmt_t(parse_t(vt) - timedelta(hours=3)), {}).get("pressure")
            return round((a - b) / 3.0, 3) if a is not None and b is not None else None
        except Exception:
            return None

    # pairs[spalengd][likan][breyta] = [(maeling, spa), ...]
    pairs = {str(b): {m: {v: [] for v, _, _ in VAR_MAP} for m in VERIFY_KEYS}
             for b in LEAD_BUCKETS}
    # [v6.4] restbias(hiti) sem var beitt vid utgafu hvers Jolly-hitapars,
    # i sömu röð og pairs[bs][JOLLY_KEY]["hiti"]. None = eldri faersla.
    jolly_rb = {str(b): [] for b in LEAD_BUCKETS}
    jolly_ncs = {str(b): [] for b in LEAD_BUCKETS}   # [v7.2] sky-nowcast vid utgafu
    n_pairs = 0
    verified_times = set()
    csv_rows = []          # fer i langtimasafnid
    # cond_pairs[likan] = [(vars_list, cell), ...] fyrir skilyrt bias
    cond_pairs = {}
    truth_rows = []        # fyrir sannleiksmaelinn, med reit
    cell_rows  = []        # (breyta, spalengd, reitur, likan, skekkja)

    _now_v = datetime.now(timezone.utc)
    n_wait = 0
    for vt, leads in arch.items():
        o = obs_by_t.get(vt)
        if not o: continue
        # [v7.3] BIDA EFTIR STOD 4271. METAR kemur fyrst (hiti i HEILUM
        # gradum, enginn thrystingur/kvidur); 4271 ~1 klst sidar med aukastof,
        # thrysting og kvidum. Adur var stadfest strax med METAR og merkt
        # "buid" - 82% sannreyndra hitamaelinga voru namundadar og
        # thrystingur/kvidur aldrei sannreynd. Bidum i allt ad OBS_WAIT_HOURS.
        if o.get("source") != "vedur.is-4271":
            try:
                if (_now_v - parse_t(vt)).total_seconds() / 3600 < OBS_WAIT_HOURS:
                    n_wait += 1
                    continue
            except Exception:
                pass
        for lead_s, entry in leads.items():
            if lead_s not in pairs: continue
            # Hver gjafi er adeins laerdur EINU SINNI a hverjum gildistima.
            # 'done' er listi af gjofum sem thegar hafa verid stadfestir -
            # ekki eitt boolean, thvi Jolly er skrad i safnid EFTIR ad
            # medlimirnir hafa verid stadfestir og maetti annars aldrei.
            done = entry.get("done")
            if done is True:                 # gamalt snid ur v2.0/2.1
                done = list(entry.get("models", {}).keys())
            elif not isinstance(done, list):
                done = []
            # [v5.1] Reitur thessa gildistima.
            #
            # ADUR: alltaf endurreiknad ur MAELDRI att (o.get("winddirection")).
            # EN vid UTGAFU er reiturinn valinn ur SPADRI att (grov_att i
            # make_forecast), thvi mæld att er ekki til fyrirfram. Ef spa og
            # maeling lenda sitt hvorum megin vid 90°-mark (algengt thegar
            # attarspa-skekkja er 30-80° eins og sannleiksmaelirinn synir),
            # thá VELDUR thetta OLIKUM REIT - og bry samanburdurinn vid
            # thrihyrningsvornina verdur OGILDUR (ber saman vid blondu sem
            # aldrei var reiknud). Stadfest með raundaemum 24.ag.
            #
            # NU: nota GEYMDA reitinn (slot["cell"], sett i archive_jolly)
            # ef til - thad ER reiturinn sem raunverulega red thyngdum/bias.
            # Fellur a gomlu adferdina (mæld att) fyrir eldri faerslur sem
            # voru skradar fyrir v5.1 og hafa ekki "cell" geymt.
            entry_is_day = entry.get("is_day")
            if entry_is_day is None:
                entry_is_day = 1   # sjalfgefid dagur ef vantar
            cell = entry.get("cell") or \
                   cond_key(o.get("winddirection"), entry_is_day >= 0.5)
            # Urkomureitur: att x thrystithroun (annar en hinir)
            cell_p = cond_key_precip(o.get("winddirection"),
                                     entry.get("dp_h"))

            for m, fcv in entry.get("models", {}).items():
                if m not in VERIFY_KEYS or m in done: continue
                used = False
                var_pairs = []
                for var, fkey, okey in VAR_MAP:
                    ov, fv = o.get(okey), fcv.get(fkey)
                    # [v7.2] Vindatt i logni er tilviljun (MAE 78° vid <1 m/s,
                    # 52° vid 1-2 m/s). Ekki laera af henni - WMO-venja.
                    if var == "att" and (o.get("windspeed") is None
                                         or o.get("windspeed") < ATT_MIN_WS):
                        continue
                    if ov is not None and fv is not None:
                        pairs[lead_s][m][var].append((ov, fv))
                        if m == JOLLY_KEY and var == "hiti":
                            jolly_rb[lead_s].append(entry.get("rb"))
                        if m == JOLLY_KEY and var == "sky":
                            jolly_ncs[lead_s].append(entry.get("ncs") or 0.0)
                        var_pairs.append((var, ov, fv))
                        # Sannleiksmaelir: geyma MED REIT svo haegt se ad
                        # sundurlida eftir vindatt x dagur/nott
                        if lead_s == TRUTH_LEAD and var != "urkoma":
                            # [v5.2] Geyma RAUNVERULEGU thyngdina sem
                            # thessi gjafi hafdi VID UTGAFU thessarar spar,
                            # ur entry["weights"] (v5.2). Fellur a None ef
                            # eldri faersla an thess - throhyrningsvornin
                            # notar tha varaleid (mel. thyngdir CURRENT).
                            _wt = (entry.get("weights", {}).get(var, {})
                                       .get(m))
                            truth_rows.append({"m": m, "v": var, "ob": ov,
                                               "fc": fv, "cell": cell,
                                               "w_issue": _wt})
                        # REIT-MAE: hvada likan er best I THESSUM adstaedum.
                        # Urkoma notar thrystireitinn, hinar att x dagur/nott.
                        _c = cell_p if var == "urkoma" else cell
                        if _c and m != JOLLY_KEY:
                            _e = abs(ang_diff(fv, ov)) if var == "att" \
                                 else abs(fv - ov)
                            cell_rows.append((var, lead_s, _c, m, _e))
                        n_pairs += 1
                        used = True
                # Skilyrt bias adeins fyrir medlimi (ekki Jolly)
                if var_pairs and m != JOLLY_KEY and cell is not None:
                    cond_pairs.setdefault(m, []).append((
                        [(v, ov, fv) for v, ov, fv in var_pairs], cell))
                if used:
                    done.append(m)
                    verified_times.add(vt)
                    # Skra i langtimasafnid med skilyrdingarbreytum
                    csv_rows.append({
                        "valid_time": vt, "lead": lead_s, "src": m,
                        "month": int(vt[5:7]), "hour": int(vt[11:13]),
                        "wd_ob": o.get("winddirection"),
                        "ws_ob": o.get("windspeed"),
                        "t_fc": fcv.get("t"), "t_ob": o.get("temperature"),
                        "w_fc": fcv.get("w"), "w_ob": o.get("windspeed"),
                        "d_fc": fcv.get("d"), "d_ob": o.get("winddirection"),
                        "p_fc": fcv.get("p"), "p_ob": o.get("precipitation"),
                        "c_fc": fcv.get("c"), "c_ob": o.get("cloud_cover"),
                        "cl_fc": fcv.get("cl"), "cm_fc": fcv.get("cm"),
                        "ch_fc": fcv.get("ch"), "cb_ob": o.get("cloud_base_ft"),
                        "auto_ob": (None if o.get("metar_auto") is None
                                    else int(bool(o.get("metar_auto")))),
                        "ncd_ob": (None if o.get("metar_ncd") is None
                                   else int(bool(o.get("metar_ncd")))),
                        "g_fc": fcv.get("g"), "g_ob": o.get("windgust"),
                        "pm_fc": fcv.get("pm"), "ps_fc": fcv.get("ps"),
                        "pr_ob": o.get("pressure"), "dp_fc": entry.get("dp_h"),
                        "dp_ob": _dp_obs(vt),
                        "td_fc": fcv.get("td"), "td_ob": _hum_obs(o)[0],
                        "rh_fc": fcv.get("rh"), "rh_ob": _hum_obs(o)[1],
                        "tw_ob": _hum_obs(o)[2],
                        "pt_fc": fcv.get("pt"),
                        "pt_ob": o.get("ptype_ob") or ("none" if o.get("has_metar") else None),
                        "season": season_of(vt[5:7]),
                        "ws850_fc": (entry.get("fx") or {}).get("ws850"),
                        "wd850_fc": (entry.get("fx") or {}).get("wd850"),
                        "t850_fc": (entry.get("fx") or {}).get("t850"),
                        "dpk_fc": (entry.get("fx") or {}).get("dpk"),
                    })
            if done:
                entry["done"] = done
                entry["verified_at"] = fmt_t(datetime.now(timezone.utc))

    if n_wait:
        print(f"  Bid eftir stod 4271: {n_wait} gildistimar (METAR eitt, < {OBS_WAIT_HOURS} klst)")
    if n_pairs == 0:
        n_done = sum(1 for l in arch.values() for e in l.values() if e.get("done"))
        print("  Ekkert nytt til stadfestingar")
        print(f"  (safnid: {len(arch)} gildistimar, {n_done} thegar stadfest, "
              f"maelingar: {len(obs_by_t)})")
        model["runs"] = model.get("runs", 0) + 1
        model["last_updated"] = datetime.now(timezone.utc).isoformat()
        return model

    globals()["_N_NEW_PAIRS"] = n_pairs
    print(f"  {n_pairs} NY stadfest por a {len(verified_times)} gildistimum")
    save_json(DATA_DIR / "forecast_archive.json", arch)   # varðveita "done"

    # --- SJALFGREINING: Jolly a moti medlimum a SOMU nyju porunum ---
    # Ef Jolly tapar her (a ferskum porum) er vandinn raunverulegur.
    # Ef hun vinnur her en tapar i skill (uppsofnu) er vandinn arfleifd
    # fra gomlum gognum sem hverfur med tima.
    for b in [6, 24]:
        bs = str(b)
        jp = pairs[bs].get(JOLLY_KEY, {})
        if not jp.get("hiti"): continue
        jmae = mae(jp["hiti"])
        mem = {}
        for m in ALL_KEYS:
            mp = pairs[bs].get(m, {})
            if mp.get("hiti"):
                mem[m] = mae(mp["hiti"])
        if not mem or jmae is None: continue
        bestm = min(mem, key=mem.get)
        print(f"  [GREINING @{b}klst hiti] Jolly {jmae:.2f} vs "
              f"besti {bestm} {mem[bestm]:.2f} vs "
              f"medaltal-medlima {sum(mem.values())/len(mem):.2f}  "
              f"(n={len(jp['hiti'])})")
        # Er Jolly nalaegt vegnu medaltali medlimanna? (sannreynir blondun)
        import statistics as _st
        jvals = [f for _, f in jp["hiti"]]
        ovals = [o for o, _ in jp["hiti"]]
        print(f"           Jolly-spa bil: {min(jvals):.1f} - {max(jvals):.1f}, "
              f"medaltal {_st.mean(jvals):.1f} | maeling medaltal {_st.mean(ovals):.1f}")
        # Merki-greining: er Jolly kerfisbundid of ha/lag?
        jbias = _st.mean(f - o for o, f in jp["hiti"])
        print(f"           Jolly bias: {jbias:+.2f}  (0 = engin kerfisbundin skekkja)")
        # Bera vid HRAA medlimi - eru their lika svona skakkir?
        for mm in list(mem)[:2]:
            mp = pairs[bs].get(mm, {})
            if mp.get("hiti"):
                mbias = _st.mean(f - o for o, f in mp["hiti"])
                print(f"           {mm} hra-bias: {mbias:+.2f}")

    # SANNLEIKSMAELIR: hraa por, engin leidretting, hlaupandi gluggi.
    # Kallad HER svo hann fai somu por og stadfestingin - jafn samanburdur.
    try:
        _truth = truth_update(truth_rows, model)
        model["_truth"] = True
        globals()["_TRUTH_TBL"] = _truth
        globals()["_TRUTH_MODEL"] = model
    except Exception as e:
        print(f"  (sannleiksmaelir: {e})")

    # --- KRUFNING: EIN stadfesting synd i heild --------------------------
    # Ef geymd Jolly-spa er ekki sama og vegin blanda af geymdum medlimum,
    # tha er eitthvad ad milli blondunar og vistunar. Thetta er eina leidin
    # ad sja thad - allt annad er agiskun.
    try:
        _bs = TRUTH_LEAD
        _j = pairs[_bs].get(JOLLY_KEY, {}).get("sky", [])
        if _j:
            _ob, _jf = _j[0]
            print(f"  KRUFNING @{_bs}klst sky (maeling {_ob:.1f}):")
            _num = _den = 0.0
            for m in ALL_KEYS:
                _mp = pairs[_bs].get(m, {}).get("sky", [])
                if not _mp:
                    continue
                _, _raw = _mp[0]
                _cor = corrected_member(model, m, _bs, cell, "sky", _raw)
                if _cor is None: _cor = _raw
                _w = (model.get("weights", {}).get("sky", {})
                          .get(_bs, {}) or {}).get(m, 0.0)
                _num += _w * _cor; _den += _w
                print(f"    {m:9} hratt {_raw:6.1f} -> leidrett {_cor:6.1f}"
                      f"  x thyngd {_w*100:4.1f}%")
            if _den > 0:
                _blend = _num / _den
                # [v7.2] nowcast (METAR) faerir birta spa vísvitandi fra blondunni
                _nc = (jolly_ncs.get(_bs) or [0.0])[0] or 0.0
                if abs(_nc) > 0.05:
                    print(f"    NOWCAST vid utgafu    {_nc:+6.1f}  (METAR-leidretting)")
                    _jf = _jf - _nc
                print(f"    REIKNUD BLANDA        {_blend:6.1f}")
                print(f"    GEYMD JOLLY-SPA       {_jf:6.1f}"
                      f"   mismunur {_jf - _blend:+.1f}")
                if abs(_jf - _blend) > KRUFNING_TOL:     # [v9.6] var 2.0
                    print(f"    OSAMRAEMI: geymd spa passar EKKI vid blondu.")
                    warn(f"KRUFNING: geymd Jolly-spa ({_jf:.1f}) passar ekki "
                         f"vid blondu ({_blend:.1f})", alvarlegt=True)
    except Exception as _e:
        print(f"  (krufning: {_e})")

    # --- UPPFAERA REIT-MAE: hver er bestur i hverjum adstaedum -----------
    if cell_rows:
        cm = model.setdefault("cell_mae", {})
        agg = {}
        for var, ls, c, m, e in cell_rows:
            a = agg.setdefault((var, ls, c, m), [0.0, 0])
            a[0] += e; a[1] += 1
        for (var, ls, c, m), (tot, n) in agg.items():
            st = cm.setdefault(var, {}).setdefault(ls, {}) \
                   .setdefault(c, {}).setdefault(m, {"mae": None, "n": 0})
            run = tot / n
            st["mae"] = round(run, 3) if st["mae"] is None else \
                        round((1 - CELLW_LR) * st["mae"] + CELLW_LR * run, 3)
            st["n"] = st.get("n", 0) + n

    n_csv = append_verify_rows(csv_rows)
    ds = verify_dataset_stats()
    span = f"{ds['first']} - {ds['last']}" if ds["first"] else "tomt"
    print(f"  Langtimasafn: +{n_csv} radir | {ds['rows']} samtals | "
          f"{ds['months']} man ({span})")

    summary = {}
    for b in LEAD_BUCKETS:
        bs = str(b)
        summary[bs] = {}
        for m in VERIFY_KEYS:
            pv = pairs[bs][m]
            if not any(pv.values()): continue

            # Jolly er MAELD en ekki leidrett - hun er thegar leidrett
            if m == JOLLY_KEY:
                store = model["lead_mae"][bs].setdefault(
                    JOLLY_KEY, {v: None for v in WEIGHT_VARS})
                store.setdefault("n", 0)
                store.setdefault("n_var", {})
                for var in WEIGHT_VARS:
                    v = circ_mae(pv[var]) if var in ANGLE_VARS else mae(pv[var])
                    if v is None: continue
                    prev = store.get(var)
                    store[var] = round(v, 3) if prev is None \
                                 else round((1 - LR) * prev + LR * v, 3)
                    store["n_var"][var] = store["n_var"].get(var, 0) + len(pv[var])
                store["n"] = store.get("n", 0) + len(pv["hiti"])

                # --- RESTLEIDRETTING A JOLLY SJALFRI ---
                # Vegid medaltal af niu leidrettum likonum getur haft SINA
                # eigin kerfisbundnu hlutdraegni sem er ekki summa hlutanna.
                # Adur var Jolly-maelingin adeins stigatafla; nu er hun inntak.
                # Jolly-spain i safninu er ThEGAR leidrett, svo thetta er
                # itrud nalgun sem gengur i nullid (heildstyring).
                jb = model.setdefault("jolly_bias", {}) \
                          .setdefault(bs, empty_bias())

                # ATH: SAFNSTYRING, ekki veldisjofnun.
                #
                # Medlimir eru geymdir OLEIDRETTIR i safninu, svo maeld
                # skekkja their er fast mark og  b <- (1-a)b + a(-nb)
                # gengur i rett gildi.
                #
                # Jolly er geymd THEGAR LEIDRETT. Skekkjan er thvi
                # EFTIRSTANDANDI rest sem inniheldur ahrif b sjalfs:
                #     err = T + b
                # Ad jafna i att ad henni gefur fastapunkt b = -T/2,
                # thad er halfa leidrettingu. Rett form er ad LEGGJA VID:
                #     b <- b + a(-err)   =>   fastapunktur b = -T
                # Safnstyring THARF vindingarvorn. An hennar safnast
                # leidrettingin upp thegar Jolly getur ekki elt raunveruleikann
                # (t.d. vindatt sem sveiflast) og hleypur ut i loftid.
                # Vid klemmum VID HVERT SKREF, ekki bara eftir a, og hofum
                # thakid edlisfraedilega rokstutt: rest yfir thessum morkum
                # er ekki hlutdraegni heldur merki um ad blandan se rong.
                # THRONG THOK. Medlimir eru geymdir HRAIR og metnir med
                # NUVERANDI bias-i; Jolly er geymd EINS OG HUN VAR BIRT.
                # Medan likanid laerir litur Jolly thvi verr ut en efni
                # standa til, og an throngs thaks færi restleidrettingin
                # ad baeta upp fyrir gamalt bias sem er thegar lagad -
                # tvofold leidretting sem getur ordid ostodug.
                # Thokin her leyfa raunverulega blonduhlutdraegni en ekki
                # eltingaleik vid laerdomssveiflur.
                for var, fn, cap in (
                        ("hiti",   bias,      JOLLY_BIAS_CAP["hiti"]),
                        ("vindur", bias,      JOLLY_BIAS_CAP["vindur"]),
                        ("att",    circ_bias, JOLLY_BIAS_CAP["att"]),
                        ("sky",    bias,      JOLLY_BIAS_CAP["sky"])):
                    if not pv[var]: continue
                    err = fn(pv[var]) or 0.0
                    # [v6.4] OPIN LYKKJA. Adur: b <- b + a(-err) thar sem err
                    # er villa BIRTU spárinnar (med b thegar alogdu). Thad er
                    # lokud lykkja med TOF = spalengd: vid 48klst ser reglan
                    # ekki ahrif eigin breytinga fyrr en 48 uppfaerslum sidar,
                    # skytur yfir og sveiflast milli thaka (hermun: +/-4.0 vid
                    # 24/48klst, rett gildi vid 1-6klst). Nu laerir hun af
                    # villu BLONDUNNAR SJALFRAR (birt villa - rb vid utgafu),
                    # sem er FAST mark oháð b - sama form og medlima-bias:
                    #     b <- (1-a) b + a (-villa_blondu)   =>   b -> -T
                    if APPLY_JOLLY_RESIDUAL.get(var):
                        if var != "hiti":
                            continue   # rb aðeins skrad fyrir hita
                        rbs = jolly_rb.get(bs, [])
                        if len(rbs) != len(pv[var]) or any(r is None for r in rbs):
                            continue   # eldri faerslur an rb - bida (<= 48 klst)
                        err_blend = err - sum(rbs) / len(rbs)
                    else:
                        # Ovirk breyta: engin restbias i birtri spa, svo birt
                        # villa ER villa blondunnar. (Gamla reglan lagdi hana
                        # saman endalaust -> "a thakinu" vidvaranirnar.)
                        err_blend = err
                    b_old = jb.get(var, 0.0)
                    a = adaptive_lr(model, f"jolly|{bs}|{var}", err_blend + b_old)
                    target = max(-cap, min(cap, -err_blend))
                    b_new = (1 - a) * b_old + a * target
                    # Takmarka eitt skref svo einn afbrigdilegur timi
                    # kippi ekki leidrettingunni til
                    b_new = max(b_old - cap * 0.15, min(b_old + cap * 0.15, b_new))
                    jb[var] = max(-cap, min(cap, b_new))
                # (throskuldur laerdur nedar fyrir medlimi)
            # Urkoma er margfoldun: heildarkvardi sem tharf er s*r,
                # thar sem r = maeling/spa a THEGAR kvardadri spa.
                if pv["urkoma"]:
                    om = mean([o for o, _ in pv["urkoma"]])
                    fm = mean([f for _, f in pv["urkoma"]])
                    if om is not None and fm and fm > 0:
                        r = om / fm
                        sc = jb.get("urkoma_scale", 1.0)
                        jb["urkoma_scale"] = max(0.6, min(1.6,
                                                 sc * (1 - LR + LR * r)))
                continue

            bias_rec = model["bias"][m][bs]

            # ATH: merkid i adaptive_lr verdur ad vera EFTIRSTANDANDI skekkja,
            # ekki hraa biasid. Medlimir eru geymdir OLEIDRETTIR svo hraa
            # biasid hefur alltaf sama formerki - thad myndi pinna LR i thak
            # ad eilifu. Eftirstandandi skekkja (nb + núverandi bias) skiptir
            # um formerki thegar leidrettingin er ordin rett.
            for var in ("hiti", "vindur", "sky"):
                if pv[var]:
                    nb = bias(pv[var]) or 0.0
                    resid = nb + bias_rec[var]
                    a = adaptive_lr(model, f"{m}|{bs}|{var}", resid)
                    bias_rec[var] = (1 - a) * bias_rec[var] + a * (-nb)
            # Vindatt: hringmedaltal, thvi 350 gr og 10 gr eru 20 gr a milli
            if pv["att"]:
                nb = circ_bias(pv["att"]) or 0.0
                bias_rec.setdefault("att", 0.0)
                resid = ((nb + bias_rec["att"] + 180.0) % 360.0) - 180.0
                a = adaptive_lr(model, f"{m}|{bs}|att", resid)
                bias_rec["att"] = (1 - a) * bias_rec["att"] + a * (-nb)

            # --- SKILYRT BIAS: safna per reit (vindatt x dagur/nott) ---
            # Uppsafnad summa+n per reit, ekki veldisjofnun - vid tharfnumst
            # fjoldans til ad meta hvort reiturinn se treystandi (shrinkage).
            cond = model.setdefault("cond_bias", {}) \
                        .setdefault(m, {}).setdefault(bs, {})
            for (var_list, cell) in cond_pairs.get(m, []):
                if cell is None: continue
                c = cond.setdefault(cell, {})
                for var, val_o, val_f in var_list:
                    if val_o is None or val_f is None: continue
                    e = c.setdefault(var, {"sum": 0.0, "n": 0})
                    if var == "att":
                        e["sum"] += ang_diff(val_f, val_o)   # spa - maeling
                    else:
                        e["sum"] += (val_f - val_o)
                    e["n"] += 1
            if pv["urkoma"]:
                update_precip_threshold(model, m, bs, pv["urkoma"])
                thr = precip_threshold(model, m, bs)
                # Kvardi laerdur A THEIM SPAM SEM KOMAST YFIR THROSKULD,
                # annars togar flod af nullum kvardann rangt
                kept = [(o, f) for o, f in pv["urkoma"] if f >= thr]
                om = mean([o for o, _ in kept]) if kept else None
                fm = mean([f for _, f in kept]) if kept else None
                if om is not None and fm and fm > 0:
                    # Eftirstandandi: hlutfall eftir ad nuverandi kvardi er notadur
                    resid = (om / (fm * bias_rec["urkoma_scale"])) - 1.0 \
                            if bias_rec["urkoma_scale"] > 0 else 0.0
                    a = adaptive_lr(model, f"{m}|{bs}|urk", resid)
                    bias_rec["urkoma_scale"] = max(0.05, min(20.0,
                        (1 - a) * bias_rec["urkoma_scale"] + a * (om / fm)))

            # --- SKYJAHULA: flokkabundin leidretting ---
            # Prosenta 0-100 hegdar sér EKKI linulega: '+5' sem virkar vid
            # 95% er gagnslaus vid 20%, thvi thakid er 100. Vid laerum thvi
            # ser vik fyrir hvern skyjaflokk, plus confusion matrix til
            # ad sja hvada flokkar ruglast.
            if pv["sky"]:
                cm  = model.setdefault("cloud_map", {}) \
                           .setdefault(m, {}).setdefault(bs, {})
                cf  = model.setdefault("cloud_confusion", {}) \
                           .setdefault(m, {})
                for ov, fv in pv["sky"]:
                    fk = cloud_class(fv)
                    ok = cloud_class(ov)
                    if fk is None or ok is None: continue
                    e = cm.setdefault(fk, {"n": 0, "fc_sum": 0.0, "obs_sum": 0.0})
                    e["n"]      += 1
                    e["fc_sum"] += fv
                    e["obs_sum"] += ov
                    cf.setdefault(fk, {})
                    cf[fk][ok] = cf[fk].get(ok, 0) + 1

            # MAE thessarar keyrslu, eftir bias-leidrettingu.
            #
            # [MIKILVAEGT] Medlimir eru geymdir HRAIR i safninu, svo their
            # tharfnast bias vid mat. JOLLY er hins vegar geymd FULLLEIDRETT
            # (archive_jolly geymir thad sem vid birtum, eftir thyngdir,
            # skilyrt bias OG restbias). Ef vid leggjum bias a hana aftur
            # her verdur TVOFOLD leidretting: maeld skekkja verdur skokk,
            # jolly_bias laerir af thvi, og naest er enn meira lagt a.
            # Thad er jakvaed afturvirkni sem lét restbias vaxa (sky +7.7
            # -> +9.5, vind -1.24 -> -1.47) og eydilagdi Jolly-spana.
            _is_jolly = (m == JOLLY_KEY)
            if _is_jolly:
                corr     = lambda var: list(pv[var])          # ENGIN vidbot
                pr_corr  = list(pv["urkoma"])
                att_corr = list(pv["att"])
            else:
                corr = lambda var: [(o, f + bias_rec[var]) for o, f in pv[var]]
                pr_corr = [(o, f * bias_rec["urkoma_scale"]) for o, f in pv["urkoma"]]
                att_corr = [(o, wrap360(f + bias_rec.get("att", 0.0)))
                            for o, f in pv["att"]]
            run_mae = {"hiti":   mae(corr("hiti")),
                       "vindur": mae(corr("vindur")),
                       "att":    circ_mae(att_corr),
                       "sky":    mae(corr("sky")),
                       "urkoma": mae(pr_corr)}

            # Safna MAE upp milli keyrslna. Hver keyrsla stadfestir adeins
            # einn nyjan gildistima per spalengd, svo eitt maelingasett
            # er alltof lidid til ad reikna thyngd ur. Vid geymum thvi
            # veldisjafnad medaltal og fjolda samanburda.
            store = model["lead_mae"][bs].setdefault(
                m, {v: None for v in WEIGHT_VARS})
            store.setdefault("n", 0)
            # Ser fjoldi per breytu - urkoma og sky berast ekki alltaf
            store.setdefault("n_var", {})
            for var in WEIGHT_VARS:
                v = run_mae.get(var)
                if v is None: continue
                prev = store.get(var)
                store[var] = round(v, 3) if prev is None \
                             else round((1 - LR) * prev + LR * v, 3)
                store["n_var"][var] = store["n_var"].get(var, 0) + len(pv[var])
            store["n"] = store.get("n", 0) + len(pv["hiti"])

            summary[bs][m] = {v: (store.get(v) or 0.0) for v in WEIGHT_VARS}
            summary[bs][m]["n"] = store["n"]

        # Thyngdir: SER RODUN FYRIR HVERJA BREYTU.
        # Hvert likan er metid fjorum sinnum og faer fjorar thyngdir.
        # Likan sem er godt i vindi en lelegt i hita faer ha vindthyngd
        # og laga hitathyngd - i stad einnar thyngdar ur hitaskekkju.
        for var in WEIGHT_VARS:
            eps   = EPS_BY_VAR[var]
            min_n = MIN_N_BY_VAR[var]
            usable = {}
            for m, st in model["lead_mae"][bs].items():
                if m == JOLLY_KEY: continue
                v  = st.get(var)
                nv = (st.get("n_var") or {}).get(var, st.get("n", 0))
                if v is not None and nv >= min_n:
                    usable[m] = v
            if not usable:
                continue

            # --- FALL-EINKUNN ------------------------------------------
            # Likan sem er meira en FAIL_RATIO x besta likanid faer 0
            # vaegi - EN vid haldum afram ad maela thad. Thad kemst inn
            # aftur eftir RECOVER_N samfelldar godar spar.
            fail = model.setdefault("failed", {}).setdefault(var, {}) \
                        .setdefault(bs, {})
            best_mae = min(usable.values())
            ratio_lim = FAIL_RATIO.get(var, 3.0)
            for m, v in list(usable.items()):
                nv = (model["lead_mae"][bs][m].get("n_var") or {}) \
                        .get(var, model["lead_mae"][bs][m].get("n", 0))
                rec = fail.get(m) or {"out": False, "streak": 0}
                ratio = v / best_mae if best_mae > 0 else 1.0

                if rec["out"]:
                    # Er thad ad na ser? Telja samfelldar godar spar.
                    if ratio <= RECOVER_TOL:
                        rec["streak"] = rec.get("streak", 0) + 1
                        if rec["streak"] >= RECOVER_N:
                            rec = {"out": False, "streak": 0}
                            print(f"    {m} kemur AFTUR INN i {var} @{bs}klst "
                                  f"({RECOVER_N} godar spar i rod)")
                    else:
                        rec["streak"] = 0
                elif nv >= FAIL_MIN_N and ratio > ratio_lim:
                    rec = {"out": True, "streak": 0}
                    print(f"    {m} {'FELLUR UT ur' if MODEL_DROP_ENABLED else 'slakt i'} {var} @{bs}klst "
                          f"(MAE {v:.1f} = {ratio:.1f}x besta {best_mae:.1f})"
                          f"{'' if MODEL_DROP_ENABLED else ' - vaegi haldid'}")
                fail[m] = rec

            # Fjarlaegja fallin likon UR THYNGDUM (en their eru afram maeld)
            active = {m: v for m, v in usable.items()
                      if not MODEL_DROP_ENABLED or not (fail.get(m) or {}).get("out")}
            if not active:          # oryggisventill: aldrei tomt
                active = dict(usable)

            inv = {m: 1.0 / (v + eps) for m, v in active.items()}
            for m, bonus in MODEL_BONUS.get(var, {}).items():
                if m in inv: inv[m] *= bonus
            tot = sum(inv.values())
            base_w = {}
            for m in ALL_KEYS:
                base_w[m] = round(inv[m] / tot, 4) if m in inv else 0.0
                model["weights"][var][bs][m] = base_w[m]

            # --- SKILYRTAR THYNGDIR ---------------------------------------
            # Fyrir hvern reit: hver er bestur I THESSUM adstaedum?
            # Shrinkage ad almennu thyngdunum eftir thvi hve thykkur
            # reiturinn er, svo thunnir reitir laeri ekki havada.
            # Fall-einkunn gildir LIKA per reit: likan sem er onytt i
            # nordanatt ad nottu faer 0 THAR en heldur vaegi annars stadar.
            cells_here = (model.get("cell_mae", {}).get(var, {})
                              .get(bs, {}) or {})
            wc = model.setdefault("weights_cell", {}).setdefault(var, {}) \
                      .setdefault(bs, {})
            for cname, per_m in cells_here.items():
                usable_c = {m: st["mae"] for m, st in per_m.items()
                            if st.get("mae") is not None
                            and st.get("n", 0) >= CELLW_MIN_N
                            and (not MODEL_DROP_ENABLED
                                 or not (fail.get(m) or {}).get("out"))}
                if len(usable_c) < 2:
                    continue
                best_c = min(usable_c.values())
                # Fall-einkunn INNAN reits
                keep = {m: v for m, v in usable_c.items()
                        if not MODEL_DROP_ENABLED or best_c <= 0
                        or v / best_c <= ratio_lim}
                if len(keep) < 2:
                    keep = dict(usable_c)
                inv_c = {m: 1.0 / (v + eps) for m, v in keep.items()}
                for m, bonus in MODEL_BONUS.get(var, {}).items():
                    if m in inv_c: inv_c[m] *= bonus
                tot_c = sum(inv_c.values())
                if tot_c <= 0:
                    continue
                n_cell = min((per_m[m].get("n", 0) for m in keep), default=0)
                alpha = cell_weight_blend(n_cell, bs)
                if alpha <= 0:
                    continue
                wc[cname] = {
                    m: round((1 - alpha) * base_w.get(m, 0.0)
                             + alpha * (inv_c[m] / tot_c if m in inv_c else 0.0), 4)
                    for m in ALL_KEYS}

    # --- Malikvardinn: er Jolly betri en besta einstaka likanid? ---
    # Reiknad SER FYRIR HVERJA BREYTU. Jolly getur verid betri i hita en
    # lakari i urkomu - eitt tal myndi fela thad.
    model.setdefault("skill", {})
    for var in WEIGHT_VARS:
        model["skill"].setdefault(var, {})
        for b in LEAD_BUCKETS:
            bs = str(b)
            lm = model["lead_mae"].get(bs, {})
            js = lm.get(JOLLY_KEY)
            if not js or js.get(var) is None:
                continue
            members = {}
            for m, st in lm.items():
                if m == JOLLY_KEY: continue
                v  = st.get(var)
                nv = (st.get("n_var") or {}).get(var, st.get("n", 0))
                if v is not None and nv >= 2:
                    members[m] = v
            if not members:
                continue
            best_m = min(members, key=members.get)
            best   = members[best_m]
            jmae   = js[var]
            # Hlutfallsbati verdur merkingarlaus thegar besta MAE naegir
            # nulli - (best-jolly)/best sprengir upp. Vid notum gólf sem
            # samsvarar maelinakvaemni breytunnar.
            floor = SKILL_FLOOR[var]
            if best < floor:
                skill = 0.0
                meaningful = False
            else:
                skill = (best - jmae) / best
                meaningful = True
            model["skill"][var][bs] = {
                "jolly_mae":   round(jmae, 3),
                "best_model":  best_m,
                "best_mae":    round(best, 3),
                "skill":       round(max(-1.0, min(1.0, skill)), 4),
                "meaningful":  meaningful,
                "mean_member": round(sum(members.values()) / len(members), 3),
                "n":           (js.get("n_var") or {}).get(var, js.get("n", 0)),
            }

    model["runs"]           = model.get("runs", 0) + 1
    model["verified_pairs"] = model.get("verified_pairs", 0) + n_pairs
    model["last_updated"]   = datetime.now(timezone.utc).isoformat()
    model["verify_history"].append({
        "time": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:00"),
        "n_pairs": n_pairs,
        "lead_mae": {b: {m: s["hiti"] for m, s in summary[b].items()}
                     for b in summary},
    })
    model["verify_history"] = model["verify_history"][-720:]

    # Skyrsla: JOLLY A MOTI BESTA MEDLIM, ser fyrir hverja breytu
    UNIT = {"hiti": "C", "vindur": "m/s", "att": "gr",
            "urkoma": "mm", "sky": "%"}
    any_skill = False
    for var in WEIGHT_VARS:
        rows = model.get("skill", {}).get(var, {})
        if not rows: continue
        any_skill = True
        print(f"  [{var}]")
        for b in LEAD_BUCKETS:
            sk = rows.get(str(b))
            if not sk: continue
            if not sk.get("meaningful", True):
                tag = "(MAE undir maelinakvaemni)"
                pct = "     -"
            else:
                tag = "BETRI" if sk["skill"] > 0 else "lakari"
                pct = f"{sk['skill']:+6.1%}"
            print(f"    {b:2d} klst  Jolly {sk['jolly_mae']:6.2f}{UNIT[var]}  "
                  f"besti {sk['best_model']:<8} {sk['best_mae']:6.2f}  "
                  f"-> {pct} {tag}  (n={sk['n']})")
    if not any_skill:
        for b in LEAD_BUCKETS:
            bs = str(b)
            if not summary.get(bs): continue
            best = sorted(summary[bs].items(), key=lambda x: x[1]["hiti"] or 99)
            line = "  ".join(f"{m}={s['hiti']:.2f}" for m, s in best[:4]
                             if s["hiti"] > 0)
            print(f"  {b:2d} klst | {line}  (Jolly ekki stadfest enn)")

    # Bestu likon per breytu vid 6 klst - synir hvort rodun er raunverulega ólik
    b6 = "6"
    tops = []
    for var in WEIGHT_VARS:
        w = model["weights"][var].get(b6, {})
        live = {m: v for m, v in w.items() if v > 0}
        if live:
            bm = max(live, key=live.get)
            tops.append(f"{var}: {bm} {live[bm]:.0%}")
    if tops:
        print("  Haest thyngd @6klst -> " + " | ".join(tops))
    return model

# --- 6. SPA ----------------------------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [SPA]  SPAGERD  <-- HER VERDUR SPAIN TIL
#  Blandar leidrettum medlimum med skilyrtum thyngdum, baetir vid
#  restleidrettingu, byggir klukkustunda- og dagaspa fyrir vefinn.
# ═══════════════════════════════════════════════════════════════════════

# [v6.6] NOWCASTING - prófað með endurspilun (26.586 pör): frávik mælingar
# frá hrárri blöndu á mælitíma er lagt á fyrstu klst og dvínar með aldri.
# @1klst: 1.31 -> 0.63 (ný mæling), 1.27 -> 0.87 (1 klst gömul). Aldrei verra.
NOWCAST_TAU      = 6.0   # klst - dvínunartími (tau 4 og 6 prófuð, 6 best)
NOWCAST_MAX_LEAD = 12    # [v7.9] < 12 klst (var 6; endurspilun: 6kl 0.92->0.90, lengra skadar)
# [v7.9] HITALEIDRETTING EFTIR ADSTAEDUM - laerd i hverri keyrslu ur langtima-
# safninu (villa medaltals likana, sidustu 300 por per spalengd, ridge-adhvarf).
# Vindhradi skyrir 17% af villudreifni: logn -> likon 1.0° of hly, >7 m/s ->
# 0.9° of kold. Kyrrar heidskirar naetur: 1.66° -> 1.03°. Allar spalengdir betri.
TEMP_REGIME_ON  = True
TEMP_REGIME_N   = 900     # [v9.1] var 300; vindatt tharf lengra minni
TEMP_REGIME_MIN = 120
TEMP_REGIME_LAM = 3.0
NOWCAST_MAX_AGE  = 3     # ekki nota mælingu eldri en 3 klst
SKY_NOWCAST_MAX_LEAD = 12   # [v6.8] ský: < 12 klst (endurspilun, tau 6 best)
WIND_NOWCAST_MAX_LEAD = 12  # [v7.4] vindur: < 12 klst
WIND_NOWCAST_TAU = 3.0      # [v7.4] endurspilun: tau 3 best (1kl 1.20 -> 1.08)

def _circ_mean_deg(ds):
    """[v9.1] Hringmedaltal vindatta (gradur); None ef engin gogn."""
    ds = [d for d in ds if d is not None]
    if not ds: return None
    s = sum(math.sin(math.radians(d)) for d in ds)
    c = sum(math.cos(math.radians(d)) for d in ds)
    return math.degrees(math.atan2(s, c)) % 360.0

def sun_elevation(vt):
    """[v9.3] Solarhaed (gradur) yfir Egilsstodum a UTC-tima 'YYYY-MM-DDTHH:MM'."""
    d = datetime.fromisoformat(vt[:16])
    n = d.timetuple().tm_yday
    h = d.hour + d.minute / 60.0
    dec = math.radians(-23.44 * math.cos(2 * math.pi * (n + 10) / 365.0))
    lat = math.radians(LAT)
    ha = math.radians(15.0 * (h - 12.0) + LON)
    return math.degrees(math.asin(math.sin(lat) * math.sin(dec)
                                  + math.cos(lat) * math.cos(dec) * math.cos(ha)))

def temp_regime_feats(ws, cf, hour, dp, wd=None, vt=None):
    """[v7.9] Breytur sem eru THEKKTAR vid utgafu (spad, ekki maelt).
    [v9.1] wd = spad vindatt -> vindur x sunnan-/nordanthattur.
    [v9.3] vt = gildistimi -> nott/dagur eftir solarhaed i stad klukku."""
    ws = min(max(ws or 0.0, 0.0), 12.0)
    cf = min(max(cf if cf is not None else 50.0, 0.0), 100.0)
    night = 1.0 if (hour < 6 or hour >= 21) else 0.0
    day = 1.0 if 12 <= hour < 18 else 0.0
    if vt:                                   # [v9.3] solarnott
        try:
            _el = sun_elevation(vt)
            night = 1.0 if _el < -2.0 else 0.0
            day = 1.0 if _el > 8.0 else 0.0
        except Exception:
            pass
    clear = (100.0 - cf) / 100.0
    calm = min(max((3.0 - ws) / 3.0, 0.0), 1.0)
    dp = max(-2.0, min(2.0, dp or 0.0))
    if wd is None:
        s_ = n_ = 0.0
    else:
        s_ = max(0.0, math.cos(math.radians(wd - 210.0)))   # S-SV-V (hnjukatheyr)
        n_ = max(0.0, math.cos(math.radians(wd - 10.0)))    # N-NA (kold hafatt)
    return [1.0, ws, math.log1p(ws), night, clear, night * clear * calm,
            calm * night, day, dp, ws * s_, ws * n_]

def _ridge(rows, ys, lam):
    """Ridge-adhvarf an numpy (9x9 kerfi, Gauss-eyding). Fasti ekki refsadur."""
    k = len(rows[0]); n = len(rows)
    A = [[0.0] * k for _ in range(k)]; b = [0.0] * k
    for x, y in zip(rows, ys):
        for i in range(k):
            b[i] += x[i] * y
            for j in range(k):
                A[i][j] += x[i] * x[j]
    for i in range(1, k):
        A[i][i] += lam * n / 100.0
    for c in range(k):                       # Gauss-eyding med hlutvali
        piv = max(range(c, k), key=lambda r: abs(A[r][c]))
        A[c], A[piv] = A[piv], A[c]; b[c], b[piv] = b[piv], b[c]
        if abs(A[c][c]) < 1e-12: return None
        for r in range(c + 1, k):
            f = A[r][c] / A[c][c]
            for j in range(c, k): A[r][j] -= f * A[c][j]
            b[r] -= f * b[c]
    x = [0.0] * k
    for i in range(k - 1, -1, -1):
        x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(i + 1, k))) / A[i][i]
    return x

def fit_temp_regime():
    """[v7.9] Laerir hitaleidrettingu per spalengd ur langtimasafninu."""
    import csv as _csv
    rows = []
    for f in sorted(VERIFY_DIR.glob("*.csv"))[-3:]:   # [v9.1] 3 man. (900 klst)
        with open(f) as fh:
            rows += list(_csv.DictReader(fh))
    def fl(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    grp = {}
    for r in rows:
        k = (r["valid_time"], int(r["lead"]))
        g = grp.setdefault(k, {"t": [], "w": [], "c": [], "d": [], "ob": None, "dp": None})
        if r["src"] == JOLLY_KEY:
            g["dp"] = fl(r.get("dp_fc"))
            continue
        for key, col in (("t", "t_fc"), ("w", "w_fc"), ("c", "c_fc"), ("d", "d_fc")):
            v = fl(r.get(col))
            if v is not None: g[key].append(v)
        if g["ob"] is None: g["ob"] = fl(r.get("t_ob"))
    coefs = {}
    for L in LEAD_BUCKETS:
        data = sorted((vt, g) for (vt, l), g in grp.items()
                      if l == L and g["ob"] is not None and len(g["t"]) >= 5
                      and g["w"] and g["c"])[-TEMP_REGIME_N:]
        if L in LONG_BUCKETS and not LONG_BUCKETS_USE:
            continue                       # [v9.7] langholf: safnar adeins
        if len(data) < (LONG_LEAD_MIN_N if L in LONG_BUCKETS else TEMP_REGIME_MIN):
            continue                       # [v9.7] langholf tharf meiri gogn
        X = [temp_regime_feats(sum(g["w"]) / len(g["w"]), sum(g["c"]) / len(g["c"]),
                               int(vt[11:13]), g["dp"], _circ_mean_deg(g["d"]), vt)
             for vt, g in data]
        y = [sum(g["t"]) / len(g["t"]) - g["ob"] for vt, g in data]
        b = _ridge(X, y, TEMP_REGIME_LAM)
        if b: coefs[str(L)] = b
    return coefs

def temp_regime_corr(coefs, lead, feats):
    """Leidretting (spa - maeling) a thessum spalengd; bruad milli spalengda."""
    if not coefs: return 0.0
    ls = sorted(int(k) for k in coefs)
    lo = max([l for l in ls if l <= max(lead, ls[0])] or [ls[0]])
    hi = min([l for l in ls if l >= min(lead, ls[-1])] or [ls[-1]])
    v = lambda L: sum(a * x for a, x in zip(coefs[str(L)], feats))
    if lo == hi: return v(lo)
    f = (lead - lo) / (hi - lo)
    return v(lo) * (1 - f) + v(hi) * f

# [v8.0] ── LANGTIMASAFN: vindvaegi og SA-regnskuggi (laert i hverri keyrslu) ──
WIND_ARCH_ON    = True
WIND_ARCH_DAYS  = 30      # gluggi fyrir RMSE hvers likans
WIND_ARCH_POWER = 3       # vaegi = (1/RMSE)^(2*POWER); endurspilun: 2-5 jafngott
WIND_ARCH_MIN_N = 20      # lagmarksfjoldi para per likan og spalengd
SE_RAIN_ON      = True
SE_RAIN_SECTOR  = (112.5, 157.5)   # SA (ASA-SSA midja)
SE_RAIN_DAYS    = 120
SE_RAIN_PRIOR   = 5.0     # mm - togar studulinn ad 1.0 thegar gogn eru fa
SE_RAIN_CLAMP   = (0.3, 1.2)
_SECT8 = ["N", "NA", "A", "SA", "S", "SV", "V", "NV"]

def _sect8(d):
    return _SECT8[int(((d + 22.5) % 360) // 45)]

def fit_archive_extras():
    """[v8.0] Les verify-safnid einu sinni: (a) RMSE vinds per likan/spalengd
    sidustu WIND_ARCH_DAYS d -> vaegi, (b) urkomuhlutfall maelt/spad per att
    (8 attir) sidustu SE_RAIN_DAYS d -> lifandi SA-studull."""
    import csv as _csv
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    t_w = (now - timedelta(days=WIND_ARCH_DAYS)).strftime("%Y-%m-%dT%H")
    t_r = (now - timedelta(days=SE_RAIN_DAYS)).strftime("%Y-%m-%dT%H")
    def fl(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    grp = {}
    for f in sorted(VERIFY_DIR.glob("*.csv"))[-5:]:
        with open(f) as fh:
            for r in _csv.DictReader(fh):
                vt = r["valid_time"]
                if vt < t_r: continue
                g = grp.setdefault((vt, r["lead"]), {})
                g[r["src"]] = r
    # (a) vindvaegi
    se = {}
    for (vt, L), g in grp.items():
        if vt < t_w: continue
        jr = g.get(JOLLY_KEY) or next(iter(g.values()))
        ob = fl(jr.get("w_ob"))
        if ob is None: continue
        for m in ALL_KEYS:
            v = fl((g.get(m) or {}).get("w_fc"))
            if v is None: continue
            a = se.setdefault(L, {}).setdefault(m, [0.0, 0])
            a[0] += (v - ob) ** 2; a[1] += 1
    ww = {}
    for L, d in se.items():
        ok = {m: (s / n) ** 0.5 for m, (s, n) in d.items() if n >= WIND_ARCH_MIN_N}
        if len(ok) < 5: continue
        raw = {m: (1.0 / max(r, 0.05)) ** (2 * WIND_ARCH_POWER) for m, r in ok.items()}
        tot = sum(raw.values())
        ww[str(lead_bucket(int(L)))] = {m: w / tot for m, w in raw.items()}
    # (b) urkoma eftir att (medlimir, ekki Jolly -> engin endurgjof)
    sec = {s: [0.0, 0.0, 0, 0] for s in _SECT8}   # spad, maelt, blautar, n
    for (vt, L), g in grp.items():
        jr = g.get(JOLLY_KEY)
        if not jr: continue
        ob = fl(jr.get("p_ob"))
        if ob is None: continue
        ps, xs, ys = [], 0.0, 0.0
        for m in ALL_KEYS:
            r = g.get(m)
            if not r: continue
            p = fl(r.get("p_fc")); d = fl(r.get("d_fc")); w = fl(r.get("w_fc"))
            if p is not None: ps.append(p)
            if d is not None and w is not None:
                xs += w * math.sin(math.radians(d)); ys += w * math.cos(math.radians(d))
        if len(ps) < 5 or (xs == 0 and ys == 0): continue
        s = _sect8(math.degrees(math.atan2(xs, ys)) % 360)
        a = sec[s]; a[0] += sum(ps) / len(ps); a[1] += ob; a[2] += (ob >= 0.1); a[3] += 1
    ks = {}
    for s_, (fc_, ob_, _w, _n) in sec.items():
        k = (ob_ + SE_RAIN_PRIOR) / (fc_ + SE_RAIN_PRIOR)
        ks[s_] = round(min(SE_RAIN_CLAMP[1], max(SE_RAIN_CLAMP[0], k)), 3)
    return ww, ks, sec

# [v8.1] ── KVIDUR: vaegi + lifandi kvordun ur langtimasafni ──
GUST_ARCH_ON   = True
GUST_ARCH_DAYS = 30
GUST_MIN_N     = 60

def _lsq(X, y, lam=1.0):
    k = len(X[0]); A = [[0.0] * k for _ in range(k)]; b = [0.0] * k
    for x, yy in zip(X, y):
        for i in range(k):
            b[i] += x[i] * yy
            for j in range(k): A[i][j] += x[i] * x[j]
    for i in range(1, k): A[i][i] += lam
    for c in range(k):
        piv = max(range(c, k), key=lambda r: abs(A[r][c]))
        A[c], A[piv] = A[piv], A[c]; b[c], b[piv] = b[piv], b[c]
        if abs(A[c][c]) < 1e-12: return None
        for r in range(c + 1, k):
            f_ = A[r][c] / A[c][c]
            for j in range(c, k): A[r][j] -= f_ * A[c][j]
            b[r] -= f_ * b[c]
    x = [0.0] * k
    for i in range(k - 1, -1, -1):
        x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(i + 1, k))) / A[i][i]
    return x

def fit_gust_model():
    """[v8.1] Per spalengdarholf: vaegi likana (1/RMSE^6) og kvordun
    maelt = a + b*vegin_blanda (+ c*vindspa Jolly a holfum 1 og 3)."""
    import csv as _csv
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    t0 = (now - timedelta(days=GUST_ARCH_DAYS)).strftime("%Y-%m-%dT%H")
    def fl(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    grp = {}
    for f in sorted(VERIFY_DIR.glob("*.csv"))[-2:]:
        with open(f) as fh:
            for r in _csv.DictReader(fh):
                if r["valid_time"] < t0: continue
                grp.setdefault((r["valid_time"], r["lead"]), {})[r["src"]] = r
    recs = {}
    for (vt, L), g in grp.items():
        j = g.get(JOLLY_KEY)
        if not j: continue
        o = fl(j.get("g_ob"))
        if o is None: continue
        v = {m: fl(g[m].get("g_fc")) for m in MODELS if m in g and fl(g[m].get("g_fc")) is not None}
        if len(v) < 5: continue
        recs.setdefault(str(lead_bucket(int(L))), []).append((o, v, fl(j.get("w_fc"))))
    out = {}
    for bs, rr in recs.items():
        if len(rr) < GUST_MIN_N: continue
        rm = {}
        for m in MODELS:
            e = [(v[m] - o) ** 2 for o, v, _ in rr if m in v]
            if len(e) >= GUST_MIN_N // 2: rm[m] = (sum(e) / len(e)) ** 0.5
        if len(rm) < 4: continue
        w = {m: (1.0 / max(r_, 0.05)) ** 6 for m, r_ in rm.items()}
        tw = sum(w.values()); w = {m: x / tw for m, x in w.items()}
        def bl(v):
            s_ = sum(w.get(m, 0) for m in v)
            return sum(v[m] * w.get(m, 0) for m in v) / s_ if s_ > 0 else None
        use_w = bs in ("1", "3")
        X, y = [], []
        for o, v, jw in rr:
            b_ = bl(v)
            if b_ is None or (use_w and jw is None): continue
            X.append([1.0, b_] + ([jw] if use_w else [])); y.append(o)
        if len(X) < GUST_MIN_N: continue
        c = _lsq(X, y)
        if not c: continue
        c[1] = min(1.5, max(0.3, c[1]))
        out[bs] = {"w": w, "c": c, "n": len(X)}
    return out

# [v8.2] ── SAMANTEKT fyrir Um-sidu: litil JSON-skra med nyjustu arangurstolum ──
SUMMARY_DAYS = 14

# [v8.5] ── METDAGAR fyrir forsidu ──
REC_MIN_T_HOURS = 1      # [v8.9] hver maeld klst telst strax (adur 20)
REC_MIN_P_HOURS = 1      # [v8.9] (adur 18)

def write_records():
    """[v8.5] Heitasti/kaldasti/hvassasti/urkomumesti dagur fra upphafi og
    fyrir hvern almanaksmanud (oll ar), reiknad ur maelingum i langtimasafni."""
    import csv as _csv
    def fl(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    obs = {}
    for f in sorted(VERIFY_DIR.glob("*.csv")):
        with open(f) as fh:
            for r in _csv.DictReader(fh):
                vt = r.get("valid_time")
                if vt and vt not in obs:
                    obs[vt] = (fl(r.get("t_ob")), fl(r.get("g_ob")), fl(r.get("p_ob")))
                else:
                    o = obs.get(vt)
                    if o and (o[0] is None or o[1] is None or o[2] is None):
                        n = (fl(r.get("t_ob")), fl(r.get("g_ob")), fl(r.get("p_ob")))
                        obs[vt] = tuple(a if a is not None else b for a, b in zip(o, n))
    days = {}
    for vt, (t, g, p) in sorted(obs.items()):
        d = days.setdefault(vt[:10], {"T": [], "G": [], "P": []})
        if t is not None: d["T"].append((t, vt))
        if g is not None: d["G"].append((g, vt))
        if p is not None: d["P"].append((p, vt))
    stats = {}
    for d, v in days.items():
        s = {}                               # [v9.0] (gildi, klukkustund)
        if len(v["T"]) >= REC_MIN_T_HOURS:
            s["hot"] = max(v["T"]); s["cold"] = min(v["T"])
        if len(v["G"]) >= REC_MIN_T_HOURS:
            s["wind"] = max(v["G"])
        if len(v["P"]) >= REC_MIN_P_HOURS:
            _wet = [vt for p, vt in v["P"] if p > 0]
            s["wet"] = (round(sum(p for p, _ in v["P"]), 1), _wet[-1] if _wet else v["P"][-1][1])
        if s: stats[d] = s
    def best(items):
        out = {}
        for k, better in (("hot", max), ("cold", min), ("wind", max), ("wet", max)):
            c = [(d, s[k][0], s[k][1]) for d, s in items if k in s]
            if c:
                d, v, t = better(c, key=lambda x: x[1])
                out[k] = {"d": d, "v": round(v, 1), "t": t}
        return out
    items = sorted(stats.items())
    rec = {"updated": fmt_t(datetime.now(timezone.utc)),
           "since": items[0][0] if items else None,
           "met": best(items),
           "months": {str(m): best([(d, s) for d, s in items if int(d[5:7]) == m])
                      for m in range(1, 13)},
           "years": {str(m): sorted({d[:4] for d, _ in items if int(d[5:7]) == m})
                     for m in range(1, 13)}}
    rec["months"] = {m: v for m, v in rec["months"].items() if v}
    rec["nd"] = {str(m): len({d for d, _ in items if int(d[5:7]) == m}) for m in range(1, 13)}
    save_json(DATA_DIR / "records.json", rec)
    _m = rec["met"]
    print("  METDAGAR: " + " | ".join(f"{k} {v['v']} ({v['d']})" for k, v in _m.items())
          + f" | {len(rec['months'])} manudir med gogn")

def write_summary():
    """Reiknar nokkrar einfaldar arangurstolur sidustu SUMMARY_DAYS daga
    ur verify-safninu og vistar i docs/data/summary.json."""
    import csv as _csv
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    t0 = (now - timedelta(days=SUMMARY_DAYS)).strftime("%Y-%m-%dT%H")
    def fl(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    grp = {}
    for f in sorted(VERIFY_DIR.glob("*.csv"))[-2:]:
        with open(f) as fh:
            for r in _csv.DictReader(fh):
                if r["valid_time"] < t0: continue
                grp.setdefault((r["valid_time"], r["lead"]), {})[r["src"]] = r
    GLOB = ["ecmwf", "icon", "gfs", "ukmo", "mfr"]
    def ang(a, b):
        d = abs(a - b) % 360
        return min(d, 360 - d)
    def mae(fc, ob, leads, angle=False, min_ws=None):
        acc = {"jolly": [], "vedur": [], "yr": [], "glob": []}
        for (vt, L), g in grp.items():
            if L not in leads: continue
            j = g.get(JOLLY_KEY)
            if not j: continue
            o, jv = fl(j.get(ob)), fl(j.get(fc))
            if o is None or jv is None: continue
            if min_ws is not None and (fl(j.get("ws_ob")) or 0) < min_ws: continue
            err = (lambda a: ang(a, o)) if angle else (lambda a: abs(a - o))
            acc["jolly"].append(err(jv))
            for k, s in (("vedur", "harmonie"), ("yr", "metno")):
                v = fl((g.get(s) or {}).get(fc))
                if v is not None: acc[k].append(err(v))
            gv = [fl(g[m].get(fc)) for m in GLOB if m in g and fl(g[m].get(fc)) is not None]
            if len(gv) >= 4 and not angle: acc["glob"].append(err(sum(gv) / len(gv)))
        return {k: (round(sum(v) / len(v), 2) if len(v) >= 20 else None) for k, v in acc.items()}
    out = {
        "updated": now.strftime("%Y-%m-%dT%H:%MZ"), "days": SUMMARY_DAYS,
        "temp_near": mae("t_fc", "t_ob", ("1", "3", "6")),
        "temp_1": mae("t_fc", "t_ob", ("1",)),
        "wind_near": mae("w_fc", "w_ob", ("1", "3", "6")),
        "dir": mae("d_fc", "d_ob", ("1", "3", "6", "12", "24"), angle=True, min_ws=2),
        "sky_1": mae("c_fc", "c_ob", ("1",)),
    }
    p = DATA_DIR / "summary.json"
    with open(p, "w") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"  SAMANTEKT: hiti naestu klst Jolly {out['temp_near']['jolly']} | "
          f"vedur.is {out['temp_near']['vedur']} | yr.no {out['temp_near']['yr']} | "
          f"hnattlikon {out['temp_near']['glob']}")
    return out

def make_forecast(fc, extras, model, obs=None):
    print("SPA:")
    if fc is None:
        print("  Engin gogn"); return None

    ft  = fc["hourly"]["time"]
    et  = {k: (v["hourly"]["time"] if v else []) for k, v in extras.items()}
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    # [v7.9] Hitaleidretting eftir adstaedum
    _trc = {}
    if TEMP_REGIME_ON:
        try:
            _trc = fit_temp_regime()
            print(f"  HITALEIDRETTING: laerd fyrir {len(_trc)} spalengdir "
                  f"({', '.join(sorted(_trc, key=int))} klst)")
        except Exception as _e:
            print(f"  (hitaleidretting sleppt: {_e})")
    # [v8.0] Vindvaegi og SA-regnskuggi ur langtimasafni
    _ww, _se_k = {}, {}
    try:
        _ww_all, _se_k_fit, _sec = fit_archive_extras()
        if WIND_ARCH_ON: _ww = _ww_all
        if SE_RAIN_ON: _se_k = _se_k_fit
        if "6" in _ww:
            print("  VINDVAEGI (RMSE " + str(WIND_ARCH_DAYS) + " d) @6klst: " + " ".join(
                f"{m} {w:.2f}" for m, w in sorted(_ww["6"].items(), key=lambda x: -x[1])))
        _sa = _sec["SA"]
        print(f"  SA-REGNSKUGGI: studull {_se_k_fit['SA']:.2f} | SA sidustu {SE_RAIN_DAYS} d: "
              f"spad {_sa[0]:.1f} mm, maelt {_sa[1]:.1f} mm, {_sa[2]} blautar klst (n={_sa[3]})"
              + ("" if SE_RAIN_ON else " [AF]"))
        print("  URKOMUSTUDLAR EFTIR ATT (lifandi): " + " | ".join(
            f"{s} {_se_k_fit[s]:.2f} ({v[2]} bl.)" for s, v in _sec.items()))
    except Exception as _e:
        print(f"  (vindvaegi/regnskuggi sleppt: {_e})")
    _gm = {}
    if GUST_ARCH_ON:
        try:
            _gm = fit_gust_model()
            if "6" in _gm:
                _c6 = _gm["6"]["c"]
                print(f"  KVIDULIKAN: {len(_gm)} spalengdir | @6klst maelt = {_c6[0]:.2f} + "
                      f"{_c6[1]:.2f} x blanda (n={_gm['6']['n']}) | vaegi: " + " ".join(
                      f"{m} {x:.2f}" for m, x in sorted(_gm["6"]["w"].items(), key=lambda q: -q[1])[:4]))
        except Exception as _e:
            print(f"  (kvidulikan sleppt: {_e})")
    def _feats_at(_i):
        _ws, _cs, _ds = [], [], []
        for _api in MODELS.values():
            _d = fc["hourly"].get(f"winddirection_10m_{_api}", [])
            if _i < len(_d) and _d[_i] is not None: _ds.append(_d[_i])
            _a = fc["hourly"].get(f"windspeed_10m_{_api}", [])
            if _i < len(_a) and _a[_i] is not None: _ws.append(_a[_i])
            _c = total_cloud(*[(fc["hourly"].get(f"{k}_{_api}", []) or [None] * (_i + 1))[_i]
                               if _i < len(fc["hourly"].get(f"{k}_{_api}", [])) else None
                               for k in ("cloud_cover_low", "cloud_cover_mid",
                                         "cloud_cover_high", "cloud_cover")])
            if _c is not None: _cs.append(_c)
        _pm = mean_series(fc, "pressure_msl")
        _dpi = ((_pm[_i] - _pm[_i - 3]) / 3.0 if _i >= 3 and _pm[_i] is not None
                and _pm[_i - 3] is not None else None)
        _hr = int(fc["hourly"]["time"][_i][11:13])
        return temp_regime_feats(sum(_ws) / len(_ws) if _ws else None,
                                 sum(_cs) / len(_cs) if _cs else None, _hr, _dpi,
                                 _circ_mean_deg(_ds), fc["hourly"]["time"][_i])
    # [v6.6] Frávik nýjustu hitamælingar frá HRÁU meðaltali líkana á mælitíma
    _nc_anom, _nc_tobs = None, None
    _nc_fixed = False        # [v9.4]
    try:
        _cand = [o for o in (obs or []) if o.get("temperature") is not None]
        if _cand:
            _last = max(_cand, key=lambda o: o["time"])
            _tobs = parse_t(_last["time"])
            _age = (datetime.now(timezone.utc) - _tobs).total_seconds() / 3600
            _ft = fc["hourly"].get("time", [])
            if _age <= NOWCAST_MAX_AGE and _last["time"] in _ft:
                _i0 = _ft.index(_last["time"])
                _v = []
                for _api in MODELS.values():
                    _a = fc["hourly"].get(f"temperature_2m_{_api}", [])
                    if _i0 < len(_a) and _a[_i0] is not None:
                        _v.append(_a[_i0])
                if len(_v) >= 5:
                    _bl0 = sum(_v) / len(_v)
                    if _trc:   # [v7.9] midad vid leidretta blondu
                        _bl0 -= temp_regime_corr(_trc, 1, _feats_at(_i0))
                    _nc_anom = _last["temperature"] - _bl0
                    _nc_tobs = _tobs
                    print(f"  NOWCAST: mæling {_last['temperature']:.1f}° kl "
                          f"{_last['time'][11:16]} á móti blöndu "
                          f"{_bl0:.1f}°{' (leidrett)' if _trc else ''} -> frávik {_nc_anom:+.2f}° "
                          f"(aldur {_age:.1f} klst)")
    except Exception as _e:
        print(f"  (nowcast sleppt: {_e})")
    # [v7.1] Thrystingur: medaltal likana + fravik nyjustu maelingar
    _pm_series = mean_series(fc, "pressure_msl")
    _pr_off, _pr_tobs = None, None
    try:
        _pc = [o for o in (obs or []) if o.get("pressure") is not None]
        if _pc:
            _lp = max(_pc, key=lambda o: o["time"])
            _ft = fc["hourly"].get("time", [])
            if _lp["time"] in _ft:
                _bp = _pm_series[_ft.index(_lp["time"])]
                if _bp is not None:
                    _pr_off, _pr_tobs = _lp["pressure"] - _bp, parse_t(_lp["time"])
                    print(f"  THRYSTINGUR: maeldur {_lp['pressure']:.1f} hPa kl "
                          f"{_lp['time'][11:16]} | likon {_bp:.1f} | fravik {_pr_off:+.1f}")
    except Exception as _e:
        print(f"  (thrystingur sleppt: {_e})")
    # [v7.4] VIND-NOWCAST: frávik nýjustu vindmælingar frá hráu meðaltali
    _ncw_anom, _ncw_tobs = None, None
    try:
        _cw = [o for o in (obs or []) if o.get("windspeed") is not None]
        if _cw:
            _lw = max(_cw, key=lambda o: o["time"])
            _tw = parse_t(_lw["time"])
            _agw = (datetime.now(timezone.utc) - _tw).total_seconds() / 3600
            _ft = fc["hourly"].get("time", [])
            if _agw <= NOWCAST_MAX_AGE and _lw["time"] in _ft:
                _i0 = _ft.index(_lw["time"])
                _vw = []
                _w1 = _ww.get("1", {})   # [v8.0] sama vaegi og blandan
                for _mk, _api in MODELS.items():
                    _a = fc["hourly"].get(f"windspeed_10m_{_api}", [])
                    if _i0 < len(_a) and _a[_i0] is not None:
                        _vw.append((_a[_i0], _w1.get(_mk, 0.0) if _w1 else 1.0))
                if len(_vw) >= 5:
                    _tw0 = sum(w for _, w in _vw)
                    _bw = (sum(v * w for v, w in _vw) / _tw0 if _tw0 > 0
                           else sum(v for v, _ in _vw) / len(_vw))
                    _ncw_anom, _ncw_tobs = _lw["windspeed"] - _bw, _tw
                    print(f"  NOWCAST VINDUR: maeling {_lw['windspeed']:.1f} m/s kl "
                          f"{_lw['time'][11:16]} a moti likonum {_bw:.1f} -> "
                          f"fravik {_ncw_anom:+.1f} (aldur {_agw:.1f} klst)")
    except Exception as _e:
        print(f"  (vind-nowcast sleppt: {_e})")
    # [v6.8] SKÝJA-NOWCAST: frávik nýjustu METAR-skýjahulu frá leiðréttri
    # blöndu á mælitíma. Endurspilun: @1klst 29.5 -> 19.8, @3klst 29.9 -> 24.7.
    _ncs_anom, _ncs_tobs = None, None
    try:
        _cc = [o for o in (obs or []) if o.get("cloud_cover") is not None]
        if _cc:
            _lc = max(_cc, key=lambda o: o["time"])
            _tc = parse_t(_lc["time"])
            _agec = (datetime.now(timezone.utc) - _tc).total_seconds() / 3600
            _ft = fc["hourly"].get("time", [])
            if _agec <= NOWCAST_MAX_AGE and _lc["time"] in _ft:
                _i0 = _ft.index(_lc["time"])
                def _gv(key, api):
                    a = fc["hourly"].get(f"{key}_{api}", [])
                    return a[_i0] if _i0 < len(a) else None
                _vs = []
                for _m, _api in MODELS.items():
                    _rc = total_cloud(_gv("cloud_cover_low", _api), _gv("cloud_cover_mid", _api),
                                      _gv("cloud_cover_high", _api), _gv("cloud_cover", _api))
                    _c = correct_cloud(_rc, model, _m, "1")
                    if _c is not None: _vs.append(_c)
                if len(_vs) >= 5:
                    _base = sum(_vs) / len(_vs)
                    _ncs_anom, _ncs_tobs = _lc["cloud_cover"] - _base, _tc
                    print(f"  NOWCAST SKY: METAR {_lc['cloud_cover']:.0f}% kl "
                          f"{_lc['time'][11:16]} á móti blöndu {_base:.0f}% -> "
                          f"frávik {_ncs_anom:+.0f} (aldur {_agec:.1f} klst)")
    except Exception as _e:
        print(f"  (skýja-nowcast sleppt: {_e})")
    all_t = set(ft)
    for v in et.values(): all_t |= set(v)
    fut = [t for t in sorted(all_t) if t >= fmt_t(now)]

    J = {"generated": datetime.now(timezone.utc).isoformat(),
         "station": {"lat": LAT, "lon": LON, "id": STATION_ID,
                     "name": "Egilsstaðir", "icao": ICAO},
         "model_name": f"Jolly v{JOLLY_VERSION}",
         "runs": model.get("runs", 0),
         "verified_pairs": model.get("verified_pairs", 0),
         "lead_buckets": LEAD_BUCKETS,
         "weights": model["weights"],
         "lead_mae": model.get("lead_mae", {}),
         "skill": model.get("skill", {}),
         "jolly_bias": model.get("jolly_bias", {}),
         "cond_bias": model.get("cond_bias", {}),
         "cloud_confusion": model.get("cloud_confusion", {}),
         "models_used": ALL_KEYS,
         "attribution": ["Vedurstofa Islands (api.vedur.is, xmlweather)",
                         "MET Norway (api.met.no) CC BY 4.0",
                         "Open-Meteo CC BY 4.0",
                         "NOAA aviationweather.gov METAR"],
         "hourly": {"time": [], "lead_hours": [], "temperature": [], "windspeed": [],
                    "winddirection": [], "windgust": [], "precipitation": [],
                    "pressure": [],      # [v7.1] thrystispa Jolly (tilraun 1)
                    "cloud_cover": [], "cloud_low": [], "cloud_mid": [],
                    "cloud_high": [], "visibility": [], "is_day": [],
                    "cell": [],  # [v5.1] reiturinn (spadri att) sem RED thyngdum/bias
                    "rb_hiti": [],       # [v6.4] restbias(hiti) sem var BEITT vid utgafu
                    "nc_sky": [],        # [v7.2] sky-nowcast leidretting vid utgafu
                    "used_weights": [],  # [v5.2] raunveruleg thyngd HVERS gjafa,
                                          # HVERRAR breytu, thessa klukkustund
                    "icon": [], "condition": [], "beaufort": [],
                    "wetbulb": [], "ptype": [],   # [v8.3] urkomugerd
                    "dewpoint": [], "humidity": [],  # [v8.4]
                    "model_temperatures":   {m: [] for m in ALL_KEYS},
                    "model_windspeeds":     {m: [] for m in ALL_KEYS},
                    "model_winddirections": {m: [] for m in ALL_KEYS},
                    "model_precipitations": {m: [] for m in ALL_KEYS},
                    "model_clouds":         {m: [] for m in ALL_KEYS}},
         # slots[i] = {"06": {icon, condition, temp}, "12":..., "18":..., "00":...}
         "daily_slots": [],
         "slot_hours": DAY_SLOTS,
         "daily": {"date": [], "temp_max": [], "temp_min": [],
                   "precipitation_total": [], "wind_avg": [],
                   "wind_dir_dominant": [], "wind_dir_dominant_deg": [],
                   "cloud_avg": [], "icon": [], "condition": []}}

    # [v8.3] Urkomugerd: lifandi mork + hvad fellur nuna
    _pt_now = None
    try:
        _pl = fit_ptype_limits(obs)
        J["ptype_limits"] = dict(_pl)
        print(f"  URKOMUGERD: snjor Tw<={_pl['snow']:.2f} | rigning Tw>={_pl['rain']:.2f} "
              f"({_pl['src']}; maelt snjor {_pl['n_snow']}, slydda {_pl.get('n_sleet', 0)}, regn {_pl['n_rain']})")
        _rec = [o for o in (obs or []) if o.get("has_metar")]
        if _rec:
            _lo = _rec[-1]
            _age = (now - parse_t(_lo["time"])).total_seconds() / 3600
            if _age <= 1.6 and _lo.get("ptype_ob"):
                _pt_now = _lo["ptype_ob"]
                print(f"  URKOMUGERD NUNA (METAR {_lo['time']}): {_pt_now} [{_lo.get('wx','')}]")
    except Exception as _e:
        print(f"  (urkomugerd sleppt: {_e})")

    _act = active_buckets(model)            # [v9.7]
    print("  SPALENGDARHOLF I NOTKUN: " + ", ".join(f"{b}kl" for b in _act)
          + "".join(f" | {b}kl: {_lm_n(model, b)} por (safnar, notar 48kl)"
                    for b in LONG_BUCKETS if b not in _act))
    _dcw = {}
    if DAYC_WIND_ON:
        try:
            _dcw = fit_day_wind(obs)
            if _dcw:
                print("  VINDLEIDRETTING DAGS 3-5: " + ", ".join(
                    f"dagur {d} {min(v for k, v in _dcw.items() if k[0] == d):+.1f}.."
                    f"{max(v for k, v in _dcw.items() if k[0] == d):+.1f} m/s"
                    for d in (3, 4, 5) if any(k[0] == d for k in _dcw)))
            else:
                print("  VINDLEIDRETTING DAGS 3-5: of litil gogn enn")
        except Exception as _e:
            print(f"  (vindleidretting dags 3-5 sleppt: {_e})")
    _end5 = fmt_t(now.replace(hour=0) + timedelta(days=6))   # [v9.7] ut dag 5
    for t in [x for x in fut if x < _end5]:
        lead = max(0, int((parse_t(t) - now).total_seconds() // 3600))
        bs   = str(lead_bucket(lead, _act))    # fyrir thyngdir og talningar
        b_lo, b_hi, b_f = lead_interp(lead, _act)    # fyrir bias - mjuk bruun
        i    = ft.index(t) if t in ft else None
        J["hourly"]["time"].append(t)
        J["hourly"]["lead_hours"].append(lead)

        T, W, P, D, C = [], [], [], [], []
        _rawT = []               # [v9.6] hrar hitaspar allra gjafa (fyrir oryggisnet)

        # Reitur thessarar klukkustundar fyrir skilyrt bias.
        # Vindatt framtidar er ekki maeld, svo vid notum GROFA attarspa
        # (medaltal hravrar attar likananna) + is_day til ad velja reit.
        raw_dirs = []
        for _m, _api in MODELS.items():
            if i is not None:
                _a = fc["hourly"].get(f"winddirection_10m_{_api}", [])
                if i < len(_a) and _a[i] is not None:
                    raw_dirs.append(_a[i])
        if raw_dirs:
            _ss = sum(math.sin(math.radians(d)) for d in raw_dirs)
            _cs = sum(math.cos(math.radians(d)) for d in raw_dirs)
            grov_att = math.degrees(math.atan2(_ss, _cs)) % 360
        else:
            grov_att = None
        _isd = None
        if i is not None:
            _a = fc["hourly"].get("is_day", [])
            if i < len(_a): _isd = _a[i]
        cur_cell = cond_key(grov_att, (_isd is None) or (_isd >= 0.5))
        # [v5.1] Geyma reitinn sem RED thyngdum/bias thessa klukkustund,
        # svo stadfesting geti sannreynt Jolly a moti REITNUM SEM HUN
        # RAUNVERULEGA NOTADI - ekki reit endurreiknudum ur mældri att.
        J["hourly"]["cell"].append(cur_cell)

        # Urkomureitur: att x THRYSTITHROUN (spad thrystifall/ris)
        _dp = None
        if i is not None:
            _pa = _pm_series             # [v7.1] medaltal likana, rett lyklad
            if 0 <= i - 3 and i < len(_pa) and _pa[i] is not None \
               and _pa[i - 3] is not None:
                _dp = (_pa[i] - _pa[i - 3]) / 3.0
        cur_cell_p = cond_key_precip(grov_att, _dp)

        def WGT(var, m):
            """
            Thyngd likans i THESSUM adstaedum. Fellur aftur a almennu
            thyngdirnar ef reiturinn hefur ekki nog gogn.
            """
            c = cur_cell_p if var == "urkoma" else cur_cell
            wc = ((model.get("weights_cell", {}).get(var, {})
                       .get(bs, {}) or {}).get(c) or {})
            w = wc[m] if m in wc else model["weights"][var][bs].get(m, 0.0)
            return (w or 0.0) ** WEIGHT_POWER.get(var, 1.0)   # [v7.7]

        # [v5.2] Safna RAUNVERULEGUM thyngdum allra gjafa, allra breyta,
        # thessa klukkustund - svo haegt se ad geyma their NAKVAEMLEGA
        # eins og thaer voru VID UTGAFU, ekki endurreikna their seinna ur
        # model-stodu sem hefur thegar breyst (weights_cell er EMA sem
        # uppfaerist i HVERRI keyrslu).
        hour_weights = {v: {} for v in WEIGHT_VARS}

        for m, api in MODELS.items():
            # Fjorar thyngdir - ein per breytu
            wv = {v: WGT(v, m) for v in WEIGHT_VARS}
            if _ww.get(bs): wv["vindur"] = _ww[bs].get(m, 0.0)   # [v8.0]
            for _v in WEIGHT_VARS: hour_weights[_v][m] = wv[_v]
            b  = model["bias"][m][bs]
            bl = model["bias"][m][b_lo]
            bh = model["bias"][m][b_hi]
            # Bias bruad milli spalengdarholfa (mjukt i stad stalls), og
            # sidan skilyrt a vindatt/dag-nott med shrinkage.
            cb_hiti = blend2(
                member_bias(model, m, b_lo, cur_cell, "hiti", bl["hiti"]),
                member_bias(model, m, b_hi, cur_cell, "hiti", bh["hiti"]), b_f)
            cb_vindur = blend2(
                member_bias(model, m, b_lo, cur_cell, "vindur", bl["vindur"]),
                member_bias(model, m, b_hi, cur_cell, "vindur", bh["vindur"]), b_f)
            cb_att = blend2(
                member_bias(model, m, b_lo, cur_cell, "att", bl.get("att",0.0)),
                member_bias(model, m, b_hi, cur_cell, "att", bh.get("att",0.0)),
                b_f, angle=False)
            cb_scale = _precip_scale(blend2(bl["urkoma_scale"], bh["urkoma_scale"], b_f))
            cb_thr   = blend2(precip_threshold(model, m, b_lo),
                              precip_threshold(model, m, b_hi), b_f)

            def g(key):
                if i is None: return None
                a = fc["hourly"].get(f"{key}_{api}", [])
                return a[i] if i < len(a) else None

            rt, rw, rp = g("temperature_2m"), g("windspeed_10m"), g("precipitation")
            rd = g("winddirection_10m")
            # Heildarhula med HAMARKSSKORUN - sky leggjast ekki saman
            rc = total_cloud(g("cloud_cover_low"), g("cloud_cover_mid"),
                             g("cloud_cover_high"), g("cloud_cover"))

            ct  = round(rt + cb_hiti, 1)                  if rt is not None else None
            if rt is not None: _rawT.append(rt)          # [v9.6]
            cw  = round(max(0, rw + cb_vindur), 1)        if rw is not None else None
            cp  = apply_precip(rp, cb_scale, cb_thr)
            cc  = correct_cloud(rc, model, m, bs)

            cd_ = round(wrap360(rd + cb_att), 1) \
                  if rd is not None else None
            J["hourly"]["model_temperatures"][m].append(ct)
            J["hourly"]["model_windspeeds"][m].append(cw)
            J["hourly"]["model_winddirections"][m].append(cd_)
            J["hourly"]["model_precipitations"][m].append(cp)
            J["hourly"]["model_clouds"][m].append(cc)

            if ct is not None and wv["hiti"]   > 0: T.append((ct, wv["hiti"]))
            if cw is not None and wv["vindur"] > 0: W.append((cw, wv["vindur"]))
            # Vindatt hefur nu SINA eigin thyngd og sitt eigid bias
            # [v7.5] (a) nota cd_ sem virdir APPLY_MEMBER_BIAS - adur var flot
            # b["att"] logd a FRAMHJA rofanum. (b) vegid med spadum vindhrada
            # likansins: sterkur vindur = areidanlegri att (endurspilun).
            if cd_ is not None and wv["att"] > 0:
                D.append((cd_, wv["att"] * max(ATT_SPEED_MIN, rw if rw is not None else 1.0)))
            if cc is not None and wv["sky"]    > 0: C.append((cc, wv["sky"]))
            if cp is not None and wv["urkoma"] > 0: P.append((cp, wv["urkoma"]))

        for k, src in extras.items():
            xv = {v: WGT(v, k) for v in WEIGHT_VARS}
            if _ww.get(bs): xv["vindur"] = _ww[bs].get(k, 0.0)   # [v8.0]
            for _v in WEIGHT_VARS: hour_weights[_v][k] = xv[_v]
            xb = model["bias"][k][bs]
            xl = model["bias"][k][b_lo]; xh = model["bias"][k][b_hi]
            xcb_hiti = blend2(
                member_bias(model, k, b_lo, cur_cell, "hiti", xl["hiti"]),
                member_bias(model, k, b_hi, cur_cell, "hiti", xh["hiti"]), b_f)
            xcb_vindur = blend2(
                member_bias(model, k, b_lo, cur_cell, "vindur", xl["vindur"]),
                member_bias(model, k, b_hi, cur_cell, "vindur", xh["vindur"]), b_f)
            xcb_att = blend2(
                member_bias(model, k, b_lo, cur_cell, "att", xl.get("att",0.0)),
                member_bias(model, k, b_hi, cur_cell, "att", xh.get("att",0.0)), b_f)
            xcb_scale = _precip_scale(blend2(xl["urkoma_scale"], xh["urkoma_scale"], b_f))
            xcb_thr   = blend2(precip_threshold(model, k, b_lo),
                               precip_threshold(model, k, b_hi), b_f)
            j  = et[k].index(t) if (src and t in et[k]) else None
            def ge(key, _src=src, _j=j):
                if _j is None or not _src: return None
                a = _src["hourly"].get(key, [])
                return a[_j] if _j < len(a) else None
            xT, xW, xP = ge("temperature"), ge("windspeed"), ge("precipitation")
            xD = ge("winddirection")
            # Hamarksskorun (MET Norway gefur login; HARMONIE gerir thad ekki
            # og fellur tha a sina heildartolu ur vedurtextanum)
            xC = total_cloud(ge("cloud_low"), ge("cloud_mid"),
                             ge("cloud_high"), ge("cloud_cover"))
            ct = round(xT + xcb_hiti, 1)                   if xT is not None else None
            if xT is not None: _rawT.append(xT)          # [v9.6]
            cw = round(max(0, xW + xcb_vindur), 1)         if xW is not None else None
            cp = apply_precip(xP, xcb_scale, xcb_thr)
            cc = correct_cloud(xC, model, k, bs)
            cd_ = round(wrap360(xD + xcb_att), 1) \
                  if xD is not None else None
            J["hourly"]["model_temperatures"][k].append(ct)
            J["hourly"]["model_windspeeds"][k].append(cw)
            J["hourly"]["model_winddirections"][k].append(cd_)
            J["hourly"]["model_precipitations"][k].append(cp)
            J["hourly"]["model_clouds"][k].append(cc)
            if ct is not None and xv["hiti"]   > 0: T.append((ct, xv["hiti"]))
            if cw is not None and xv["vindur"] > 0: W.append((cw, xv["vindur"]))
            if cd_ is not None and xv["att"] > 0:
                D.append((cd_, xv["att"] * max(ATT_SPEED_MIN, xW if xW is not None else 1.0)))
            if cc is not None and xv["sky"]    > 0: C.append((cc, xv["sky"]))
            if cp is not None and xv["urkoma"] > 0: P.append((cp, xv["urkoma"]))

        # [v5.2] Geyma thyngdir thessarar klukkustundar - eitt gildi i
        # J["hourly"]["used_weights"] per klukkustund, sama index og time/cell.
        J["hourly"]["used_weights"].append(hour_weights)

        def wa(p):
            if not p: return None
            tw = sum(w for _, w in p)
            return round(sum(v * w for v, w in p) / tw, 2) if tw > 0 else None

        def wang(p):
            if not p: return None
            tw = sum(w for _, w in p)
            if tw == 0: return None
            ss = sum(math.sin(math.radians(v)) * w for v, w in p)
            cs = sum(math.cos(math.radians(v)) * w for v, w in p)
            return round(math.degrees(math.atan2(ss / tw, cs / tw)) % 360, 1)

        temp, wind, prec = wa(T), wa(W), wa(P)
        wdir, cloud      = wang(D), wa(C)
        _lg = {"t": t, "bl": temp, "wb": wind, "pb": prec, "cb": cloud}   # [v9.3]
        if _trc and temp is not None and i is not None:   # [v7.9]
            try:
                temp = round(temp - temp_regime_corr(_trc, max(1, lead), _feats_at(i)), 2)
            except Exception:
                pass

        _lg["tr"] = (round(temp - _lg["bl"], 2)
                     if temp is not None and _lg["bl"] is not None else None)

        # --- RESTLEIDRETTING A JOLLY ---
        # Blondan sjalf getur haft hlutdraegni sem er ekki summa hlutanna.
        # Hun er laerd af Jolly-maelingunni og notud her, svo lykkjan se lokud.
        jbl = (model.get("jolly_bias") or {}).get(b_lo)
        jbh = (model.get("jolly_bias") or {}).get(b_hi)
        jb = None
        if jbl and jbh:
            jb = {k2: blend2(jbl.get(k2, 0.0), jbh.get(k2, 0.0), b_f)
                  for k2 in ("hiti", "vindur", "att", "sky")}
            jb["urkoma_scale"] = blend2(jbl.get("urkoma_scale", 1.0),
                                        jbh.get("urkoma_scale", 1.0), b_f)
        if jb:
            if temp is not None and APPLY_JOLLY_RESIDUAL.get("hiti"):
                temp = round(temp + jb.get("hiti", 0.0), 2)
            if wind is not None and APPLY_JOLLY_RESIDUAL.get("vindur"):
                wind = round(max(0.0, wind + jb.get("vindur", 0.0)), 2)
            if wdir is not None and APPLY_JOLLY_RESIDUAL.get("att"):
                wdir = round(wrap360(wdir + jb.get("att", 0.0)), 1)
            if prec is not None and APPLY_JOLLY_RESIDUAL.get("urkoma"):  # [v7.6] var "alltaf notadur"
                prec = round(max(0.0, prec * jb.get("urkoma_scale", 1.0)), 2)
            if cloud is not None and APPLY_JOLLY_RESIDUAL.get("sky"):
                cloud = min(100.0, max(0.0, cloud + jb.get("sky", 0.0)))

        # [v8.0] Lifandi urkomustudull eftir spadri att (SA = regnskuggi)
        if prec is not None and wdir is not None and _se_k:
            prec = round(prec * _se_k.get(_sect8(wdir), 1.0), 2)

        # [v6.4] Skra restbias(hiti) sem RAUNVERULEGA var lagt a thessa
        # klukkustund (0 ef ekkert). Stadfesting notar thad til ad laera af
        # villu BLONDUNNAR, ekki birtu spárinnar - rýfur endurgjafarlykkjuna.
        _rb = 0.0
        if jb and temp is not None and APPLY_JOLLY_RESIDUAL.get("hiti"):
            _rb = round(jb.get("hiti", 0.0), 3)
        J["hourly"]["rb_hiti"].append(_rb)

        # [v6.6] Nowcast á fyrstu klukkustundirnar, dvínar með aldri frávíksins
        if _nc_anom is not None and not _nc_fixed and temp is not None and i is not None:
            _nc_fixed = True     # [v9.4] fravik midad vid vegnu blonduna, einu sinni
            try:
                _v9 = []
                for _api in MODELS.values():
                    _a9 = fc["hourly"].get(f"temperature_2m_{_api}", [])
                    if i < len(_a9) and _a9[i] is not None:
                        _v9.append(_a9[i])
                if len(_v9) >= 5:
                    _um = sum(_v9) / len(_v9)
                    if _trc:
                        _um -= temp_regime_corr(_trc, 1, _feats_at(i))
                    _off = _um - temp
                    _nc_anom = _nc_anom + _off
                    print(f"  NOWCAST (v9.4): ovegid medaltal {_um:.1f}° en vegin blanda "
                          f"{temp:.1f}° -> fravik faert um {_off:+.2f}° i {_nc_anom:+.2f}°")
            except Exception as _e:
                print(f"  (nowcast-faersla sleppt: {_e})")
        _t_pre_nc = temp
        if _nc_anom is not None and temp is not None and lead < NOWCAST_MAX_LEAD:
            _ag = (parse_t(t) - _nc_tobs).total_seconds() / 3600
            if _ag >= 0:
                temp = round(temp + _nc_anom * math.exp(-_ag / NOWCAST_TAU), 2)
        _lg["rb"] = _rb
        _lg["nc"] = (round(temp - _t_pre_nc, 2)
                     if temp is not None and _t_pre_nc is not None else None)
        # [v9.6] ORYGGISNET: Jolly ma ekki fara langt ut fyrir bil likananna
        _lg["env"] = 0.0
        _mg = temp_envelope_margin(lead)
        if _mg is not None and temp is not None and len(_rawT) >= 6:
            _tc = min(max(_rawT) + _mg, max(min(_rawT) - _mg, temp))
            if abs(_tc - temp) > 1e-9:
                _lg["env"] = round(_tc - temp, 2)
                temp = round(_tc, 2)
        _LAYER_LOG.append(_lg)
        if _ncw_anom is not None and wind is not None and lead < WIND_NOWCAST_MAX_LEAD:
            _agw2 = (parse_t(t) - _ncw_tobs).total_seconds() / 3600
            if _agw2 >= 0:
                wind = round(max(0.0, wind + _ncw_anom * math.exp(-_agw2 / WIND_NOWCAST_TAU)), 2)
        # [v9.7] vindleidretting dags 3-5 (hlidrun, minnkandi upplausn)
        _lg["dw"] = 0.0
        if _dcw and wind is not None and lead > 48:
            _c = _dcw.get(day_slot(lead, int(t[11:13])))
            if _c:
                _w0 = wind
                wind = round(max(0.0, wind - _c), 2)
                _lg["dw"] = round(wind - _w0, 2)
        _c_pre = cloud
        if _ncs_anom is not None and cloud is not None and lead < SKY_NOWCAST_MAX_LEAD:
            _agc = (parse_t(t) - _ncs_tobs).total_seconds() / 3600
            if _agc >= 0:
                cloud = min(100.0, max(0.0, cloud + _ncs_anom * math.exp(-_agc / NOWCAST_TAU)))
        # [v7.2] skrá hve mikið nowcast færði skýin - krufning dregur það frá
        J["hourly"]["nc_sky"].append(round(cloud - _c_pre, 2)
                                     if (cloud is not None and _c_pre is not None) else 0.0)

        # --- GREINING: syna blondu OG restbias fyrir ALLAR breytur ---
        # Adeins fyrir NUVERANDI stund (lead 0-1) svo haegt se ad bera
        # beint saman vid nyjustu maelingu - ekki framtidarspa.
        if lead <= 1 and temp is not None:
            _bt, _bw, _bc = wa(T), wa(W), wa(C)
            _bd = wang(D)
            _jh = jb.get("hiti", 0.0) if jb else 0.0
            _jw = jb.get("vindur", 0.0) if jb else 0.0
            _jc = jb.get("sky", 0.0) if jb else 0.0
            _jd = jb.get("att", 0.0) if jb else 0.0
            print(f"  [SPA-GREINING @{lead}klst - berid saman vid maelingu ofar]")
            print(f"    hiti  : blanda {_bt} {_jh:+.2f} -> {temp}")
            print(f"    vindur: blanda {_bw} {_jw:+.2f} -> {wind}")
            print(f"    att   : blanda {_bd} {_jd:+.1f} -> {wdir}")
            print(f"    sky   : blanda {_bc} {_jc:+.1f} -> "
                  f"{round(cloud) if cloud is not None else None}")
            print(f"    medlimir i blondu: hiti={len(T)} vindur={len(W)} "
                  f"sky={len(C)} att={len(D)} (af {len(ALL_KEYS)})")
            for _nm, _n in (("hiti", len(T)), ("vindur", len(W)),
                            ("sky", len(C)), ("att", len(D))):
                if _n < 4:
                    warn(f"adeins {_n} medlimir i {_nm}-blondu (af "
                         f"{len(ALL_KEYS)}) - fjolbreytni tapast")
            # Hrair medlimir - til ad sja hvort BIAS eda BLONDUN skemmir
            _raw_t = [round(v,1) for v,_ in T]
            _raw_w = [round(v,1) for v,_ in W]
            print(f"    leidrettir medlimir hiti: {_raw_t}")
            print(f"    leidrettir medlimir vind: {_raw_w}")

        def avg_raw(prefix):
            if i is None: return None
            return mean([fc["hourly"].get(f"{prefix}_{a}", [None] * (i + 1))[i]
                         if i < len(fc["hourly"].get(f"{prefix}_{a}", [])) else None
                         for a in MODELS.values()])

        c_low, c_mid  = avg_raw("cloud_cover_low"), avg_raw("cloud_cover_mid")
        c_high, vis   = avg_raw("cloud_cover_high"), avg_raw("visibility")
        cape, gust    = avg_raw("cape"), avg_raw("windgusts_10m")
        isd           = avg_raw("is_day")
        is_day        = (isd is None) or (isd >= 0.5)

        J["hourly"]["temperature"].append(temp)
        J["hourly"]["windspeed"].append(wind)
        J["hourly"]["winddirection"].append(wdir)
        # [v8.1] Vegin og kvordud kvidaspa
        _gb = _gm.get(bs) if _gm else None
        if _gb and i is not None:
            _vals = []
            for _mk, _api in MODELS.items():
                _a = fc["hourly"].get(f"windgusts_10m_{_api}", [])
                if i < len(_a) and _a[i] is not None and _mk in _gb["w"]:
                    _vals.append((_a[i], _gb["w"][_mk]))
            _tw = sum(x for _, x in _vals)
            if _tw > 0:
                _b = sum(v * x for v, x in _vals) / _tw
                _c = _gb["c"]
                _g = _c[0] + _c[1] * _b + (_c[2] * (wind or 0.0) if len(_c) > 2 else 0.0)
                gust = max(_g, wind or 0.0, 0.0)
        J["hourly"]["windgust"].append(round(gust, 1) if gust is not None else None)
        # [v7.1] THRYSTISPA JOLLY, tilraun 1: medaltal likana (sjavarmal) +
        # fravik maelingar fra blondu a maelitima, dvinar a ~24 klst.
        _pv = _pm_series[i] if (i is not None and i < len(_pm_series)) else None
        if _pv is not None and _pr_off is not None and lead >= 0:
            _pv = _pv + _pr_off * math.exp(-max(0.0, (parse_t(t) - _pr_tobs)
                                                .total_seconds() / 3600) / 24.0)
        J["hourly"]["pressure"].append(round(_pv, 1) if _pv is not None else None)
        J["hourly"]["precipitation"].append(prec)
        J["hourly"]["cloud_cover"].append(round(cloud) if cloud is not None else None)
        J["hourly"]["cloud_low"].append(round(c_low) if c_low is not None else None)
        J["hourly"]["cloud_mid"].append(round(c_mid) if c_mid is not None else None)
        J["hourly"]["cloud_high"].append(round(c_high) if c_high is not None else None)
        J["hourly"]["visibility"].append(round(vis) if vis is not None else None)
        J["hourly"]["is_day"].append(1 if is_day else 0)
        # [v8.3] votlukuluhiti: daggarmarksbil likana lagt a hita Jolly
        _t_raw, _td_raw = avg_raw("temperature_2m"), avg_raw("dew_point_2m")
        _tw = temp
        if temp is not None and _t_raw is not None and _td_raw is not None:
            _tw = wet_bulb(temp, td=temp - max(0.0, _t_raw - _td_raw))
        _pt = precip_type(temp, _tw)
        if _pt_now and lead <= 2 and (prec or 0) > 0.05:
            _pt = _pt_now
        J["hourly"]["wetbulb"].append(round(_tw, 1) if _tw is not None else None)
        _tdj = _rhj = None
        if temp is not None and _t_raw is not None and _td_raw is not None:
            _tdj = temp - max(0.0, _t_raw - _td_raw)
            _rhj = 100.0 * _esat(_tdj) / _esat(temp)
        J["hourly"]["dewpoint"].append(round(_tdj, 1) if _tdj is not None else None)
        J["hourly"]["humidity"].append(round(_rhj) if _rhj is not None else None)
        J["hourly"]["ptype"].append(_pt if (prec or 0) > 0.05 else None)
        J["hourly"]["icon"].append(
            determine_icon(cloud, prec, temp, is_day, vis, wind, cape, _pt))
        J["hourly"]["condition"].append(
            describe(cloud, prec, temp, vis, wind, cape, _pt))
        J["hourly"]["beaufort"].append(beaufort(wind))

    # Dagleg samantekt
    H, days = J["hourly"], {}
    for i, t in enumerate(H["time"]):
        d = t[:10]
        days.setdefault(d, {"T": [], "W": [], "D": [], "P": [], "C": [],
                            "icons": [], "conds": []})
        for k, arr in (("T", "temperature"), ("W", "windspeed"),
                       ("D", "winddirection"), ("P", "precipitation"),
                       ("C", "cloud_cover")):
            if H[arr][i] is not None: days[d][k].append(H[arr][i])
        if H["is_day"][i] == 1:
            days[d]["icons"].append(H["icon"][i])
            days[d]["conds"].append(H["condition"][i])

    # Uppflettitafla: gildistimi -> vísitala, til ad finna raufirnar
    idx_of = {t: i for i, t in enumerate(H["time"])}

    def slot_data(day_str, slot):
        """
        Saekir tákn/lysingu/hita fyrir eina tímaraut.
        '00' er midnaetti NAESTA dags - thad lykur deginum.
        """
        if slot == "00":
            dt = datetime.strptime(day_str, "%Y-%m-%d") + timedelta(days=1)
            key = dt.strftime("%Y-%m-%d") + "T00:00"
        else:
            key = f"{day_str}T{slot}:00"
        i = idx_of.get(key)
        if i is None:
            return None
        return {
            "icon":      H["icon"][i],
            "condition": H["condition"][i],
            "temp":      H["temperature"][i],
            "precip":    H["precipitation"][i],
            "cloud":     H["cloud_cover"][i],
        }

    for d, v in days.items():
        dom_dir = dom_deg = None
        if v["D"]:
            labels  = [deg_to_dir(x) for x in v["D"]]
            dom_dir = Counter(labels).most_common(1)[0][0]
            match   = [x for x, l in zip(v["D"], labels) if l == dom_dir]
            ss = sum(math.sin(math.radians(x)) for x in match)
            cs = sum(math.cos(math.radians(x)) for x in match)
            dom_deg = round(math.degrees(math.atan2(ss, cs)) % 360, 1)
        cavg = mean(v["C"])
        J["daily"]["date"].append(d)
        J["daily"]["temp_max"].append(round(max(v["T"]), 1) if v["T"] else None)
        J["daily"]["temp_min"].append(round(min(v["T"]), 1) if v["T"] else None)
        J["daily"]["precipitation_total"].append(round(sum(v["P"]), 1) if v["P"] else 0)
        J["daily"]["wind_avg"].append(round(mean(v["W"]), 1) if v["W"] else None)
        J["daily"]["wind_dir_dominant"].append(dom_dir)
        J["daily"]["wind_dir_dominant_deg"].append(dom_deg)
        J["daily"]["cloud_avg"].append(round(cavg) if cavg is not None else None)
        J["daily"]["icon"].append(
            Counter(v["icons"]).most_common(1)[0][0] if v["icons"] else "overcast")
        J["daily"]["condition"].append(
            Counter(v["conds"]).most_common(1)[0][0] if v["conds"] else "")
        J["daily_slots"].append({sl: slot_data(d, sl) for sl in DAY_SLOTS})

    try:
        J["extremes"] = find_extremes(fc, extras, J["daily"]["date"])   # [v9.7]
        for _x in J["extremes"]:
            print(f"  OFGAMERKI {_x['date']}: {_x['label']} "
                  f"({_x['n']} af {_x['of']} spam, mest {_x['max']})")
    except Exception as _e:
        J["extremes"] = []
        print(f"  (ofgamerki sleppt: {_e})")
    filled = sum(1 for sd in J["daily_slots"]
                 for sl in DAY_SLOTS if sd.get(sl))
    print(f"  OK {len(H['time'])} klst | {len(J['daily']['date'])} dagar | "
          f"{filled} timaraufir fylltar")
    return J

# ═══════════════════════════════════════════════════════════════════════
#  [YFIRLIT]  YFIRLIT I LOGG
#  YFIRLIT-taflan, skilyrt bias, skilyrtar thyngdir, fallin likon.
# ═══════════════════════════════════════════════════════════════════════

def print_coverage(model, fc, extras):
    """
    Yfirlit yfir hvada gjafi skilar hverri breytu og hvada thyngd hann
    hefur fengid. Thetta svarar spurningunni "virkar thetta a oll likonin"
    empiriskt i hverri keyrslu i stad thess ad giska.
    """
    print("YFIRLIT (@6 klst):")
    print("  gjafi      hiti        vindur      att         urkoma      sky")

    RAW = {"hiti": "temperature_2m", "vindur": "windspeed_10m",
           "att": "winddirection_10m",
           "urkoma": "precipitation", "sky": "cloud_cover"}
    bs = "6"
    lm = model.get("lead_mae", {}).get(bs, {})

    def has_raw(m):
        """Skilar hvada breytur gjafinn skilar i HRAU spanni."""
        out = {}
        if m in MODELS and fc:
            api = MODELS[m]
            for v, key in RAW.items():
                arr = fc["hourly"].get(f"{key}_{api}", [])
                out[v] = any(x is not None for x in arr)
        elif m in extras and extras.get(m):
            src = extras[m]["hourly"]
            keymap = {"hiti": "temperature", "vindur": "windspeed",
                      "att": "winddirection",
                      "urkoma": "precipitation", "sky": "cloud_cover"}
            for v, key in keymap.items():
                out[v] = any(x is not None for x in src.get(key, []))
        else:
            out = {v: False for v in WEIGHT_VARS}
        return out

    dead = []
    for m in ALL_KEYS:
        raw  = has_raw(m)
        cells = []
        for v in WEIGHT_VARS:
            w  = model["weights"].get(v, {}).get(bs, {}).get(m, 0.0)
            st = lm.get(m, {})
            n  = (st.get("n_var") or {}).get(v, 0)
            e  = st.get(v)
            if not raw.get(v):
                cells.append("  --gogn   ")
            elif e is None or n < MIN_N_BY_VAR[v]:
                cells.append(f" bid n={n:<3} ")
            else:
                cells.append(f"{e:5.1f} {w:4.0%} ")
        if not any(raw.values()):
            dead.append(m)
        print(f"  {m:9s} " + "".join(cells))

    # Jolly sjalf - til samanburdar, an thyngdar
    jst = lm.get(JOLLY_KEY)
    if jst:
        cells = []
        for v in WEIGHT_VARS:
            e = jst.get(v)
            cells.append(f"{e:5.1f}   -  " if e is not None else "  bid     ")
        print("  " + "-" * 62)
        print(f"  {'JOLLY':9s} " + "".join(cells))
        # [v5.6] RESTBIAS VID ALLAR SPALENGDIR - adur adeins @6klst.
        # Thetta var siðasta blinda svaedid eftir v5.3: ef restbias er a
        # thakinu vid 24/48klst saum vid thad ALDREI, thott hun vaeri
        # rett lykluð allan timann. Serstok ahersla a 24/48 - STAKAR
        # linur MERKTAR ⚡ svo their skera sig ur i loggnum.
        for _bs in [str(b) for b in LEAD_BUCKETS]:
            jb = (model.get("jolly_bias") or {}).get(_bs)
            if not jb:
                continue
            # [v5.8] VIDVORUN ADEINS FYRIR VIRKAR LEIDRETTINGAR. Adur var
            # engin athugun a APPLY_JOLLY_RESIDUAL her - vindur/att/sky
            # eru OVIRK (thjalfud en aldrei beitt), svo their a thakinu
            # hefur NULL ahrif a spa. Samt fylltist STADA-blokkin af 8
            # atridum um thetta - gagnslaus vidvorun sem faldi hitt sem
            # raunverulega skiptir mali. Nu adeins hropad fyrir breytur
            # sem eru RAUNVERULEGA notadar i spanni.
            for _v, _cap in (("hiti", JOLLY_BIAS_CAP.get("hiti", 1.5)),
                             ("vindur", JOLLY_BIAS_CAP.get("vindur", 1.5)),
                             ("att", JOLLY_BIAS_CAP.get("att", 12.0)),
                             ("sky", JOLLY_BIAS_CAP.get("sky", 12.0))):
                if not APPLY_JOLLY_RESIDUAL.get(_v):
                    continue
                _val = abs(jb.get(_v, 0.0) or 0.0)
                if _cap and _val >= _cap * 0.95:
                    warn(f"restbias {_v} @{_bs}klst a thakinu "
                         f"({jb.get(_v,0):+.2f} af {_cap}) - naer ekki "
                         f"jafnvaegi", alvarlegt=(_bs in ("24","48")))
            _on  = [v for v in ("hiti","vindur","att","sky")
                    if APPLY_JOLLY_RESIDUAL.get(v)]
            _off = [v for v in ("hiti","vindur","att","sky")
                    if not APPLY_JOLLY_RESIDUAL.get(v)]
            _tag = (f"  (VIRK: {','.join(_on) or '-'} | "
                    f"OVIRK: {','.join(_off) or '-'})")
            _star = " ⚡" if _bs in ("24","48") else ""
            print(f"  restbias@{_bs}klst{_star}{_tag}   hiti {jb.get('hiti',0):+.2f}  "
                  f"vind {jb.get('vindur',0):+.2f}  "
                  f"att {jb.get('att',0):+.1f}  "
                  f"urk x{jb.get('urkoma_scale',1):.2f}  "
                  f"sky {jb.get('sky',0):+.1f}")

    if dead:
        print(f"  ENGIN GOGN: {', '.join(dead)} -> thyngd 0 a ollum breytum")

    # [v5.3] YFIRLIT VIÐ ALLAR SPALENGDIR - adur var ADEINS synt vid 6klst
    # (thessi 'bs = "6"' fastlyklun ofar), svo vid vissum ALDREI hvernig
    # Jolly og medlimir stodu sig vid 1/3/12/24/48 klst - nam var i lagi
    # (cell_mae/weights_cell/cond_bias eru RETT lyklud eftir spalengd), en
    # SKYRSLUGERDIN sjalf var blind. Nu: eitt yfirlit per spalengd, hiti.
    print()
    print("YFIRLIT HITA VID ALLAR SPALENGDIR (MAE í °C, þyngd í svigum):")
    print("  gjafi    " + "".join(f"{str(b)+'kl':>11}" for b in LEAD_BUCKETS))
    for m in list(ALL_KEYS) + [JOLLY_KEY]:
        row = []
        for b in LEAD_BUCKETS:
            _bs = str(b)
            _lm = model.get("lead_mae", {}).get(_bs, {}).get(m, {})
            _n  = (_lm.get("n_var") or {}).get("hiti", 0)
            _e  = _lm.get("hiti")
            if m == JOLLY_KEY:
                # [v5.4] SYNA 'n' fyrir JOLLY LIKA - adur sast adeins MAE,
                # svo tolur eins og 3.08 vid 24kl gatu verid 1 hávaðapar
                # eda 200 stodug pör, og vid höfðum ENGA leið að greina þar á milli.
                row.append(f"{_e:5.2f}(n{_n:<3})" if _e is not None else "  bid n=0  ")
            else:
                _w = model.get("weights", {}).get("hiti", {}).get(_bs, {}).get(m, 0.0)
                if _e is None or _n < MIN_N_BY_VAR["hiti"]:
                    row.append(f"  bid n={_n:<3}")
                else:
                    row.append(f"{_e:5.2f}({_w:3.0%})")
        if m == JOLLY_KEY:
            print("  " + "-"*(9+11*len(LEAD_BUCKETS)))
        print(f"  {m:9s}" + "".join(f"{c:>11}" for c in row))

    # [v5.3] Skilyrt bias VID ALLAR SPALENGDIR - adur adeins @6klst.
    # [v6.0] UTVIKKAD I VINDUR - vid RANNSOKUM 'vindur @48klst versnar
    # 3 daga i rod' og fundum ad member_bias() hefur EKKERT THAK, en
    # sast ALDREI i loggnum fyrir adrar breytur en hita. Nu birt fyrir
    # BAEDI svo vid getum SED hvort skilyrt vindbias er ad reka.
    cb = model.get("cond_bias", {})
    if cb:
        for _var, _lbl, _unit in (("hiti", "HITABIAS", "°"),
                                   ("vindur", "VINDBIAS", "m/s")):
            for _bs in [str(b) for b in LEAD_BUCKETS]:
                print(f"  SKILYRT {_lbl} (@{_bs} klst, reitir med >= "
                      f"{COND_MIN_N} por):")
                shown = False
                for m in ALL_KEYS:
                    cells = (cb.get(m, {}) or {}).get(_bs, {})
                    parts = []
                    for cell in ["N-dagur","A-dagur","S-dagur","V-dagur",
                                 "N-nott","A-nott","S-nott","V-nott"]:
                        e = (cells.get(cell) or {}).get(_var)
                        if e and e["n"] >= COND_MIN_N:
                            parts.append(f"{cell} {-(e['sum']/e['n']):+.2f}(n{e['n']})")
                    if parts:
                        print(f"    {m:9s} " + "  ".join(parts))
                        shown = True
                if not shown:
                    print("    (reitir enn ad byggjast upp - tharf fleiri stadfestingar)")

    # [v6.2] SKYJAKORT - fyrsta sinn synilegt. Sky notar ALLT ANNAD
    # kerfi en hiti/vindur/att: flokkabundid eftir EIGIN SPA (ekki
    # vindatt x dagur/nott), i cloud_map i stad cond_bias. Synum NAFNVIRDI
    # (fyrir lead-deyfingu) svo ver sjaum hratt gagnasafnad segir, og
    # merkjum hvada flokkar ná MIN_CLOUD_N.
    cm = model.get("cloud_map", {})
    if cm:
        for _bs in [str(b) for b in LEAD_BUCKETS]:
            print(f"  SKYJAKORT (@{_bs} klst, flokkar med >= "
                  f"{MIN_CLOUD_N} por, nafnvirdi fyrir spalengdar-deyfingu):")
            shown = False
            for m in ALL_KEYS:
                flokkar = (cm.get(m, {}) or {}).get(_bs, {})
                parts = []
                for fk in ["heidskirt","lettskyjad","skyjad_hluta",
                          "halfskyjad","mestu_skyjad","alskyjad"]:
                    e = flokkar.get(fk)
                    if e and e.get("n", 0) >= MIN_CLOUD_N:
                        shift = e["obs_sum"]/e["n"] - e["fc_sum"]/e["n"]
                        parts.append(f"{fk} {shift:+.1f}(n{e['n']})")
                if parts:
                    print(f"    {m:9s} " + "  ".join(parts))
                    shown = True
            if not shown:
                print("    (flokkar enn ad byggjast upp - tharf fleiri stadfestingar)")
    print("  ('--gogn' = gjafinn skilar ekki breytunni | "
          "'bid' = of fair samanburdir enn)")

    # [v5.3] SKILYRTAR THYNGDIR VID ALLAR SPALENGDIR - adur adeins @6klst.
    # weights_cell er RETT lyklad eftir spalengd nu thegar (v4.1) - thetta
    # var eingongu skyrslugerd sem faldi 1/3/12/24/48 klst algjorlega.
    wc_all = model.get("weights_cell", {})
    if wc_all:
        for _bs in [str(b) for b in LEAD_BUCKETS]:
            any_shown = False
            lines = []
            for var in WEIGHT_VARS:
                cells = (wc_all.get(var, {}).get(_bs, {}) or {})
                if not cells:
                    continue
                for cname in sorted(cells):
                    w = cells[cname]
                    top = sorted(((v, k) for k, v in w.items() if v > 0),
                                 reverse=True)[:3]
                    if top:
                        txt = " | ".join(f"{k} {v*100:.0f}%" for v, k in top)
                        lines.append(f"    {var:7} {cname:10} {txt}")
                        any_shown = True
            if any_shown:
                print(f"  SKILYRTAR THYNGDIR @{_bs}klst (hver er bestur i hvada adstaedum):")
                for ln in lines: print(ln)
    # Sannleiksmaelirinn - obrengladur samanburdur
    try:
        truth_print(globals().get("_TRUTH_TBL") or {})
    except Exception as e:
        print(f"  (sannleikstafla: {e})")
    # [v5.3] Fallin likon VID ALLAR SPALENGDIR - adur adeins @6klst.
    # failed{} er RETT lyklad eftir spalengd nu thegar - eingongu
    # skyrslugerdin var blind a 1/3/12/24/48 klst.
    _f = model.get("failed", {})
    for _bs in [str(b) for b in LEAD_BUCKETS]:
        _lines = []
        for _v in WEIGHT_VARS:
            _o = sorted(m for m, r in (_f.get(_v, {}).get(_bs, {}) or {}).items()
                        if r.get("out"))
            if _o:
                _lines.append(f"    {_v}: {', '.join(_o)}")
        if _lines:
            print(f"  FALLIN LIKON @{_bs}klst (0 vaegi, enn maeld, geta komid aftur):")
            for _l in _lines:
                print(_l)


# --- 7. VISTA --------------------------------------------------------------
# ═══════════════════════════════════════════════════════════════════════
#  [KEYRSLA]  VISTUN OG KEYRSLA
#  Skrifar JSON + logg med STODU-blokk efst. main() og _run().
# ═══════════════════════════════════════════════════════════════════════

def save_log(tee):
    """
    Vistar loggann i repoid, MED STODU-BLOKK EFST.
    Blokkin er sett fremst svo eitt augnablik nagi til ad sja hvort
    eitthvad se ad - i stad thess ad lesa 200 linur.
    """
    if tee is None: return
    try:
        body = tee.text()
        (DATA_DIR / "last_run.log").write_text(
            health_block() + body, encoding="utf-8")
    except Exception as e:
        sys.__stdout__.write(f"  Gat ekki vistad logg: {e}\n")



def build_hourly_obs(obs, fcast):
    """[v8.7] Maelingar lidinna klukkustunda dagsins (fra kl. 00 ad fyrstu
    spaklukkustund), svo forsidan syni raunverulegan hita i dag."""
    times = (fcast.get("hourly") or {}).get("time") or []
    if not times or not obs:
        return {}
    first = times[0]
    day0 = first[:10] + "T00:00"
    keys = ("temperature", "windspeed", "winddirection", "windgust",
            "precipitation", "cloud_cover")
    out = {k: [] for k in ("time",) + keys}
    for o in sorted(obs, key=lambda x: x.get("time", "")):
        t = o.get("time", "")
        if not (day0 <= t < first) or o.get("temperature") is None:
            continue
        out["time"].append(t)
        for k in keys:
            out[k].append(o.get(k))
    return out

def build_hourly_past(arch, fcast):
    """[v7.8] Lidnar klukkustundir dagsins EINS OG THEIM VAR SPAD, ur spasafninu
    (stysta spalengd sem til er). "Naestu dagar" synir thaer daufar."""
    times = (fcast.get("hourly") or {}).get("time") or []
    if not times:
        return {}
    first = times[0]
    day0 = first[:10] + "T00:00"
    out = {k: [] for k in ("time", "temperature", "windspeed", "winddirection",
                           "windgust", "precipitation", "cloud_cover")}
    for vt in sorted(v for v in arch if day0 <= v < first):
        best = None
        for L, sl in (arch.get(vt) or {}).items():
            jv = ((sl or {}).get("models") or {}).get(JOLLY_KEY)
            if jv and jv.get("t") is not None and (best is None or int(L) < best[0]):
                best = (int(L), jv)
        if not best:
            continue
        jv = best[1]
        out["time"].append(vt); out["temperature"].append(jv.get("t"))
        out["windspeed"].append(jv.get("w")); out["winddirection"].append(jv.get("d"))
        out["windgust"].append(jv.get("g")); out["precipitation"].append(jv.get("p"))
        out["cloud_cover"].append(jv.get("c"))
    return out

def print_recent_skill(days=7):
    """[v7.2] RAUNVERULEGT MAE sidustu daga beint ur langtimasafninu.
    Hlaupandi medaltolin (lead_mae) draga med ser gamla sogu og geta verid
    villandi; thessi tafla er reiknud beint ur sannreyndum porum."""
    import csv as _csv
    rows = []
    for f in sorted(VERIFY_DIR.glob("*.csv"))[-2:]:
        with open(f) as fh:
            rows += list(_csv.DictReader(fh))
    if not rows:
        return
    def fl(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    tmax = max(r["valid_time"] for r in rows)
    cut = fmt_t(parse_t(tmax) - timedelta(days=days))
    rows = [r for r in rows if r["valid_time"] >= cut]
    V = [("hiti", "t_fc", "t_ob", "°C"), ("vindur", "w_fc", "w_ob", "m/s"),
         ("att", "d_fc", "d_ob", "gr"), ("sky", "c_fc", "c_ob", "%"),
         ("urkoma", "p_fc", "p_ob", "mm")]
    by = {}
    for r in rows:
        by.setdefault((r["valid_time"], r["lead"]), {})[r["src"]] = r
    print("=" * 64)
    print(f"  SIDUSTU {days} DAGAR - raunverulegt MAE ur langtimasafni")
    print(f"  (att adeins vid vind >= {ATT_MIN_WS:.0f} m/s)")
    print(f"  {'breyta':8}{'':10}" + "".join(f"{str(L)+'kl':>8}" for L in LEAD_BUCKETS))
    for var, fk, ok, unit in V:
        acc = {L: {"j": [], "m": [], "each": {}} for L in LEAD_BUCKETS}
        for (vt, L), srcs in by.items():
            L = int(L)
            if L not in acc or JOLLY_KEY not in srcs: continue
            ob = fl(srcs[JOLLY_KEY].get(ok))
            if ob is None: continue
            if var == "att" and (fl(srcs[JOLLY_KEY].get("ws_ob")) or 0) < ATT_MIN_WS:
                continue
            err = (lambda f: abs(ang_diff(f, ob))) if var == "att" else (lambda f: abs(f - ob))
            jf = fl(srcs[JOLLY_KEY].get(fk))
            mv = [fl(srcs[m].get(fk)) for m in ALL_KEYS if m in srcs]
            mv = [x for x in mv if x is not None]
            if jf is None or len(mv) < 5: continue
            acc[L]["j"].append(err(jf))
            if var == "att":
                _sx = sum(math.sin(math.radians(x)) for x in mv)
                _cx = sum(math.cos(math.radians(x)) for x in mv)
                mean = math.degrees(math.atan2(_sx, _cx)) % 360
            else:
                mean = sum(mv) / len(mv)
            acc[L]["m"].append(err(mean))
            for m in ALL_KEYS:
                x = fl(srcs.get(m, {}).get(fk)) if m in srcs else None
                if x is not None: acc[L]["each"].setdefault(m, []).append(err(x))
        def cell(v): return f"{sum(v)/len(v):8.2f}" if v else f"{'-':>8}"
        print(f"  {var:8}{'Jolly':10}" + "".join(cell(acc[L]["j"]) for L in LEAD_BUCKETS))
        print(f"  {'':8}{'medaltal':10}" + "".join(cell(acc[L]["m"]) for L in LEAD_BUCKETS))
        # [v7.5] Beinn samanburdur vid thad sem folk ser annars stadar
        for _src, _lbl in (("metno", "yr.no"), ("harmonie", "vedur.is")):
            print(f"  {'':8}{_lbl:10}" + "".join(
                cell(acc[L]["each"].get(_src, [])) if len(acc[L]["each"].get(_src, [])) >= 5
                else f"{'-':>8}" for L in LEAD_BUCKETS))
        best = []
        for L in LEAD_BUCKETS:
            e = {m: sum(v)/len(v) for m, v in acc[L]["each"].items() if len(v) >= 5}
            best.append(f"{min(e.values()):8.2f}" if e else f"{'-':>8}")
        print(f"  {'':8}{'besta':10}" + "".join(best))
        print(f"  {'':8}{'n':10}" + "".join(f"{len(acc[L]['j']):8d}" for L in LEAD_BUCKETS))

def print_2448_tracker():
    """
    [v5.6] SÉRSTAKUR REKJARI FYRIR 24 OG 48 KLST - "ofur ahersla" spalengdir.

    [v5.7] UTVIKKAD I ALLAR FIMM BREYTUR - ekki bara hita. Notandi benti a
    ad CELLW_LEAD_TRUST (v5.6) gildir fyrir ALLAR breytur i WEIGHT_VARS,
    ekki bara hita (sama lykkja i weights_cell-utreikningi). Fram ad thessu
    saum vid ADEINS hvort hiti batnadi/versnadi - blint a hvort breytingin
    hjalpadi eda skadadi vind/att/sky/urkomu a somu spalengdum.

    Synir I EINNI BLOKK, fyrir HVERJA breytu:
      - dag-fyrir-dag throun MAE ur mae_history.json
      - VIDVORUN ef versnar 3 daga i rod / FOGNUD ef batnar 3 daga i rod
    Og fyrir HVORA spalengd (24/48), stodu leidretinga sem eiga serstaklega
    vid: member_bias (adeins skilgreint fyrir hita i dag) og CELLW_LEAD_TRUST.
    """
    hist = load_json(DATA_DIR / "mae_history.json", {"days": []})
    days = hist.get("days", [])
    if not days:
        return
    UNIT = {"hiti": "C", "vindur": "m/s", "att": "gr",
            "urkoma": "mm", "sky": "%"}
    print()
    print("═" * 60)
    print("  24-48 KLST REKJARI (ofur-ahersla spalengdir, allar breytur)")
    print("═" * 60)

    for bs in ("24", "48"):
        mb_on = _member_bias_on("hiti", bs)
        cwt = CELLW_LEAD_TRUST.get(bs, "?")
        print(f"  --- @{bs}klst ---  member_bias(hiti)="
              f"{'VIRK' if mb_on else 'ovirk'}  CELLW_LEAD_TRUST={cwt}")
        for var in WEIGHT_VARS:
            vals = []
            for d in days[-7:]:
                v = (d.get(var, {}).get(bs, {}) or {}).get(JOLLY_KEY)
                vals.append((d["d"][5:], v))
            shown = [f"{lbl}:{v:.2f}" for lbl, v in vals if v is not None]
            u = UNIT.get(var, "")
            print(f"    {var:7} ({u:4}): " +
                  " -> ".join(shown or ["(engin saga enn)"]))

            nums = [v for _, v in vals if v is not None]
            if len(nums) >= 3 and nums[-1] > nums[-2] > nums[-3]:
                warn(f"{var} @{bs}klst VERSNAR 3 daga i rod "
                     f"({nums[-3]:.2f} -> {nums[-2]:.2f} -> {nums[-1]:.2f})",
                     alvarlegt=True)
            elif len(nums) >= 3 and nums[-1] < nums[-2] < nums[-3]:
                print(f"      ✓ batnar 3 daga i rod "
                      f"({nums[-3]:.2f} -> {nums[-2]:.2f} -> {nums[-1]:.2f})")
    print("═" * 60)

def append_mae_history(model):
    """
    Geymir EITT snapshot a dag af MAE hvers gjafa (@6klst, allar breytur)
    + Jolly sjalfrar, i docs/data/mae_history.json. Thetta er ADSKILID
    fra jolly_model.json - engin ahrif a spa eda naam, adeins gagnasafn
    fyrir bakvirka throun-graf a vefnum (Nanar-sidan).

    Eitt gildi A DAG (ekki a klst fresti) - annars vex skrain of hratt og
    dag-fyrir-dag throun er hvort ed er thad sem skiptir mali, ekki
    klukkustunda-suð.
    """
    path = DATA_DIR / "mae_history.json"
    hist = load_json(path, {"days": []})
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    # [v5.6] GEYMA ALLAR SPALENGDIR, ekki bara 6klst - naudsynlegt fyrir
    # 24/48klst rekjarann. Byggt eins: row[var][bs][gjafi] = MAE.
    row = {"d": today}
    for var in WEIGHT_VARS:
        row[var] = {}
        for b in LEAD_BUCKETS:
            bs = str(b)
            lm = model.get("lead_mae", {}).get(bs, {})
            row[var][bs] = {}
            for m in list(ALL_KEYS) + [JOLLY_KEY]:
                v = (lm.get(m) or {}).get(var)
                if v is not None:
                    row[var][bs][m] = round(v, 3)

    if hist["days"] and hist["days"][-1]["d"] == today:
        hist["days"][-1] = row           # uppfaera daginn i stad thess ad tvitaka
    else:
        hist["days"].append(row)
    hist["days"] = hist["days"][-90:]    # 90 daga gluggi - nog fyrir throun
    save_json(path, hist)


def save(model, fcast):
    save_json(DATA_DIR / "jolly_model.json", model)
    try:
        append_mae_history(model)
    except Exception as e:
        print(f"  (mae_history: {e})")
    if fcast:
        save_json(DATA_DIR / "jolly_forecast.json", fcast)
    log = load_json(DATA_DIR / "run_log.json", [])
    log.append({"time": datetime.now(timezone.utc).isoformat(),
                "runs": model.get("runs", 0),
                "verified_pairs": model.get("verified_pairs", 0),
                "status": "ok" if fcast else "partial",
                "version": JOLLY_VERSION})
    save_json(DATA_DIR / "run_log.json", log[-168:])
    print("VISTAD")

# --- MAIN ------------------------------------------------------------------
def main():
    tee = Tee()
    sys.stdout = tee
    try:
        _run()
    finally:
        sys.stdout = sys.__stdout__
        save_log(tee)


def _run():
    print("=" * 64)
    print(f"JOLLY v{JOLLY_VERSION}  "
          f"{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}")
    print("Eiginleg spastadfesting eftir spalengd | 9 gjafar | stod 571 + BIEG")
    print("=" * 64)

    metar        = fetch_metar()
    obs, _fresh  = fetch_and_store_observations(metar)
    fc           = fetch_forecasts()
    extras       = {"harmonie": fetch_harmonie(),
                    "metno":    fetch_metno()}

    print("LIKAN:")
    model = load_model()

    fetch_foehn()                           # [v8.6]
    arch  = archive_forecast(fc, extras)
    model = verify_and_train(arch, obs, model)
    fcast = make_forecast(fc, extras, model, obs)
    arch  = archive_jolly(arch, fcast)      # eftir spa - Jolly er nidurstadan
    try:
        fcast["hourly_past"] = build_hourly_past(arch, fcast)
    except Exception as _e:
        print(f"  (lidnar klst dagsins: {_e})")
    try:
        fcast["hourly_obs"] = build_hourly_obs(obs, fcast)      # [v8.7]
    except Exception as _e:
        print(f"  (maelingar dagsins: {_e})")
    print_coverage(model, fc, extras)
    save(model, fcast)
    if ARCHIVE_RAW_ON:
        try:
            archive_raw(fc, extras, fcast, obs, metar)     # [v9.3]
        except Exception as _e:
            print(f"  (hragagnasafn sleppt: {_e})")
    try:
        write_summary()          # [v8.2]
    except Exception as _e:
        print(f"  (samantekt sleppt: {_e})")
    try:
        write_records()          # [v8.5]
    except Exception as _e:
        print(f"  (samantekt sleppt: {_e})")
    try:
        print_2448_tracker()
    except Exception as _e:
        print(f"  (24-48 rekjari: {_e})")
    try:
        print_recent_skill(7)
    except Exception as _e:
        print(f"  (7 daga tafla: {_e})")

    print("=" * 64)
    for var in WEIGHT_VARS:
        w6 = model["weights"].get(var, {}).get("6", {})
        top = sorted(((m, v) for m, v in w6.items() if v > 0),
                     key=lambda x: -x[1])[:4]
        if top:
            print(f"Thyngdir {var:7s} @6klst: "
                  + " | ".join(f"{m} {v:.0%}" for m, v in top))
    # Sogusamanburdur: throun milli keyrslna (t.d. restbias sem vex)
    try:
        _jb6 = (model.get("jolly_bias") or {}).get("6") or {}
        for _m in health_history({
                "t": fmt_t(datetime.now(timezone.utc)),
                "v": JOLLY_VERSION,
                "np": globals().get("_N_NEW_PAIRS", 0),
                "rb": {k: _jb6.get(k) for k in ("hiti","vindur","att","sky")}}):
            warn(_m, alvarlegt=True)
    except Exception as _e:
        print(f"  (heilsusaga: {_e})")

    print()
    print(health_block().rstrip())
    print()
    print(f"Keyrslur {model.get('runs',0)} | "
          f"stadfest por {model.get('verified_pairs',0)}")
    sk = model.get("skill", {})
    shown = False
    for var in WEIGHT_VARS:
        rows = sk.get(var, {})
        if not rows: continue
        parts = [f"{b}kl {rows[str(b)]['skill']:+.0%}"
                 for b in LEAD_BUCKETS if str(b) in rows]
        if parts:
            print(f"Jolly {var:7s} a moti besta likani: " + " | ".join(parts))
            shown = True
    if not shown:
        print("Jolly ekki stadfest enn - kemur eftir naestu klukkustund")
    print("=" * 64)

if __name__ == "__main__":
    main()
