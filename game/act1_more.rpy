## HỒI 1 — phần mở rộng #######################################################

## Chỉ có khi đã xem ít nhất một kết thúc: dẫn tới kết ẩn E.
label m1_other_way:
    if not ng:
        return
    "Tôi dừng ở cửa sau. Có gì đó không ổn, và tôi không gọi tên được. Như một bài hát tôi biết lời mà chưa từng nghe."
    "Lối trước có đèn đường. Lối sau có mái che."
    menu:
        "Mưa nặng hạt hơn."
        "Đi lối hẻm sau, như mọi khi.":
            "Chân tôi rẽ trước khi đầu tôi kịp nghĩ."
            return
        "Đi lối trước, dưới đèn đường." (secret=True) if ng:
            jump ending_e

## Mười một ngày giữa con hẻm và cuộc gọi
label m1_harbor:
    play music "audio/bgm_warm.wav" fadein 2.0
    scene bg_dock_morning with slowfade
    "Tôi kể cho đúng thứ tự. Giữa đêm mưa đó và cuộc gọi là mười một ngày, và mười một ngày đó là lần cuối đời tôi còn đơn giản."
    show ren work normal at p_left with dissolve
    "Sáu giờ sáng, bến số bốn. Mùi dầu máy, mùi cá, mùi cà phê pha lại lần thứ ba. Việc của tôi là chuyển những thứ nặng từ chỗ này sang chỗ kia. Không ai lừa được ai về một bao xi măng."
    show tomas smile at p_right with dissolve
    tomas smile "Ren! Lưng cậu làm bằng gì vậy? Để phần cho người khác với."
    "Tomas, tổ trưởng tổ bốc xếp. Anh ấy bốn mươi, trông như năm mươi, và cười như mười lăm."
    show niko happy at p_mid behind ren with dissolve
    niko happy "Cha, con vác được hai bao rồi này!"
    tomas normal "Con vác hai bao, rồi mai nằm liệt hai ngày. Một thôi."
    $ niko_met = True
    "Đó là Niko, con trai anh ấy. Mười chín tuổi, tay dài, lúc nào cũng có mẩu bút chì gài sau tai. Cậu nhóc vẽ thuyền lên mọi thứ: vỏ bao, vé xe, mu bàn tay mình."
    niko happy "Anh Ren, anh coi cái này. Thuyền này không cần buồm. Em tính rồi. Nếu có tiền học đóng tàu thì em làm thật."
    ren normal "Học phí bao nhiêu?"
    niko happy "Nhiều lắm. Em làm ở đây ba năm là đủ. Bốn năm, nếu cha em cứ bắt em vác một bao."
    menu:
        "Cậu nhóc chìa bản vẽ ra. Góc giấy dính dầu."
        "Góp ý thật lòng: mũi thuyền nặng quá.":
            ren normal "Mũi nặng. Chở đầy là nó chúi xuống. Anh vác cả đời, anh biết trọng lượng nó nằm đâu."
            niko lost "...Trời. Đúng thật. Anh nên đi học mới phải."
            "Cậu nhóc xóa, vẽ lại, rồi viết ở góc giấy: “Cố vấn: Ren”. Đó là lần đầu tên tôi nằm trên một tờ giấy vì lý do tử tế."
        "Đưa cậu nhóc năm đồng. “Góp cổ phần.”":
            ren awkward "Năm đồng. Anh mua cái bánh lái."
            niko happy "Anh thành cổ đông rồi nhé. Em ghi sổ đàng hoàng đấy."
            "Năm đồng là bữa trưa của tôi. Tôi nhịn, và thấy no một cách kỳ quặc."
    tomas normal "Đừng cho nó hy vọng quá, Ren."
    "Anh ấy nói vậy nhưng mắt nhìn con trai như nhìn mặt trời mọc."

    scene bg_ren_room with slowfade
    show ren work tired at p_left with dissolve
    "Buổi tối, tôi nấu cháo. Bà ngồi bên cửa sổ, vá cái áo khoác tôi đã bảo vứt đi từ mùa trước."
    show ba worry at p_right with dissolve
    ba worry "Tay con sao thế?"
    ren normal "Con băng cho một người. Dính thuốc đỏ thôi."
    ba gentle "Người ta có cảm ơn không?"
    ren awkward "Cậu ta hỏi con muốn bao nhiêu tiền."
    ba gentle "Tội nghiệp."
    ren normal "Con không sao mà."
    ba gentle "Bà nói cậu ấy cơ. Phải thế nào thì một người mới nghĩ gạc cũng có giá."
    "Bà tôi từng làm thợ may cho những nhà trên đồi, suốt ba mươi năm. Bà biết số đo của nhiều người giàu hơn cả bác sĩ của họ."
    ba gentle "Người trên đồi họ lạ lắm, Ren. Bà từng khâu áo cho một phu nhân. Cô ấy dặn may thêm cái túi kín trong lớp lót. Bà hỏi để đựng gì, cô ấy bảo: đựng đường về."
    ren "Rồi cô ấy có về không?"
    ba worry "Bà không biết. Cô ấy không quay lại lấy áo."
    "Bà ho. Tay ôm ngực một lúc hơi lâu. Bà bảo tại gió."
    menu:
        "Tiền khám là chín mươi đồng. Trong hộp thiếc còn một trăm hai."
        "Ép bà đi khám ngay ngày mai.":
            ren normal "Mai con xin nghỉ buổi sáng. Bà đi khám."
            ba stern "Chín mươi đồng để người ta bảo bà già rồi à?"
            "Chúng tôi đi. Người ta bảo bà già rồi, và cần chụp thêm một tấm phim giá bốn trăm. Bà gấp tờ giấy lại, nhét dưới lọ đường. Tôi thấy, và tôi không nói."
        "Tin bà. Để dành tiền cho tháng sau.":
            "Bà bảo tại gió. Tôi đóng cửa sổ lại, như thể việc đó giải quyết được chuyện gì."
            "Về sau tôi đã sống lại buổi tối này nhiều lần. Lần nào tôi cũng đóng cửa sổ."
    "Đêm thứ mười, trên đường về, tôi thấy chiếc xe đen không biển số đậu cách nhà hai con phố. Đèn tắt. Có người ngồi trong."
    "Tôi tự bảo mình rằng thành phố này thiếu gì xe đen."
    if ng:
        menu:
            "Biển số bị tháo. Tôi biết chính xác sẽ thấy gì nếu cúi xuống nhìn qua cửa kính. Làm sao tôi biết được?"
            "Cúi xuống nhìn." (secret=True) if ng:
                "Marcus Thorne ngồi sau tay lái, tuy tôi chưa từng gặp ông ấy. Trên đùi ông là một tập hồ sơ. Trang đầu có ảnh bà tôi, và một con số được khoanh tròn: bốn trăm hai mươi nghìn."
                "Con số đó phải bốn ngày nữa bác sĩ mới đọc cho tôi nghe."
                $ echo("car")
                "Họ đã biết. Họ biết trước cả tim bà tôi."
            "Đi thẳng về nhà.":
                "Tôi bước nhanh hơn. Cảm giác đó bám theo tới tận cầu thang, rồi thôi."
    return

## Tuần huấn luyện và câu đố bàn trà
label m1_training:
    scene bg_vane_dining with slowfade
    show marcus stern at p_right
    show ren assistant tired at p_left
    with dissolve
    "Tuần đầu tiên, Marcus dạy tôi cách đi. Tôi tưởng mình đã biết đi từ năm một tuổi."
    marcus stern "Gót trước. Không, cậu đang giẫm. Sàn nhà này biết kêu, và cậu chủ nghe được nó kêu ở tầng nào."
    ren tired "Cậu ấy không ngủ à?"
    marcus "Cậu ấy ngủ nhẹ."
    "Ông dạy tôi mở cửa bằng tay trái, để tay phải rảnh. Ông không giải thích tay phải rảnh để làm gì."
    marcus "Khi rót rượu, nhìn vào tay khách. Đừng nhìn mặt. Mặt được luyện rồi. Tay thì ít ai luyện."
    ren normal "Ông học mấy thứ này ở đâu?"
    marcus alert "Ở chỗ người ta trả giá cho việc không học."
    "Ông ấy có một vết sẹo chạy vòng quanh cổ tay trái, mảnh và đều. Khi thấy tôi nhìn, ông kéo tay áo xuống, không vội, như người ta đậy một cái nồi."
    menu:
        "Giờ nghỉ năm phút. Ông ấy đứng, tôi ngồi."
        "“Ông làm ở đây lâu chưa?”":
            marcus stern "Mười chín năm, tính tới tháng sau."
            ren normal "Vậy ông thấy cậu Caelen lớn lên."
            marcus "Tôi thấy cậu ấy cao lên."
            "Phải tới nửa đêm tôi mới hiểu là ông ấy vừa sửa lời tôi."
        "“Vết sẹo đó là dây thừng, phải không?”":
            $ shift(marcus_trust=1)
            marcus alert "...Dây cáp. Bến số hai, hồi tôi bằng tuổi cậu."
            ren normal "Tôi làm bến số bốn. Có người mất cả bàn tay vì dây cáp."
            marcus stern "Đi tiếp thôi. Gót trước."
            "Giọng ông ấy vẫn vậy. Nhưng hôm đó ông cho tôi ăn trưa trước ông."

    "Ngày thứ sáu, ông đặt trước mặt tôi bốn cái ấm và một danh sách."
    marcus stern "Bốn vị khách. Bốn loại trà. Pha nhầm một tách ở cái nhà này còn tệ hơn đánh nhau. Tôi sẽ không nhắc lại những gì tôi biết về họ."
    ren tired "Ông có thể nhắc lại chậm hơn không?"
    marcus "Không."
    window hide
    $ ok = play_puzzle("puzzle_match", title="Bàn trà của nhà Vane", goal="Bấm vào ô trà để đổi loại. Mỗi vị khách một loại, không ai trùng ai.",
        clues=["Thẩm phán Orlan không chịu được vị cay và ghét mùi khói.",
            "Ông chủ ngân hàng Dace dị ứng với mọi loại hoa. Đại úy Holt uống trà khói từ hồi còn ở mặt trận, không gì khác.",
            "Nhà báo Ivy Renn đang viêm họng, nhưng cứ ngửi thấy gừng là hắt hơi.",
            "Bạch trà chỉ còn đủ một ấm. Cậu chủ dặn để dành cho người có quyền ký lệnh khám nhà."],
        rows=["Thẩm phán Orlan", "Ông Dace", "Ivy Renn", "Đại úy Holt"],
        options=["Trà khói", "Bạch trà", "Trà gừng", "Trà hoa cúc"], answer=[1, 2, 3, 0],
        hint="Bắt đầu từ người chỉ uống một thứ, rồi hỏi: ai là người ký được lệnh khám nhà?")
    if ok:
        $ shift(marcus_trust=1)
        marcus soft "Đúng cả bốn."
        "Ông uống thử tách trà gừng, gật đầu một cái ngắn. Sau này tôi mới biết trong nhà này nó tương đương một tràng pháo tay."
        marcus "Cậu nghe được cả những chỗ người ta không nói. Giữ lấy cái đó. Đừng khoe nó."
    else:
        $ shift(devotion=1)
        "Tôi pha nhầm. Ông Dace nổi mẩn đỏ tới tận cổ. Caelen xin lỗi thay tôi, duyên dáng, trước mặt tất cả."
        show caelen uniform gentle at p_mid with dissolve
        caelen gentle "Không sao đâu, Ren. Ai cũng có lúc làm tôi mất mặt."
        "Cậu ta mỉm cười khi nói thế. Suốt tuần sau tôi dậy từ bốn giờ để học thuộc các loại trà."
    return

## Bài học đọc người
label m1_reading:
    play music "audio/bgm_velvet.wav" if_changed
    scene bg_private_suite with slowfade
    show caelen uniform scheming at p_right
    show ren assistant normal at p_left
    with dissolve
    "Caelen gọi những buổi tối thứ Năm là “giờ học”. Cậu ta ngồi sau bàn cờ, tôi đứng, và chúng tôi mổ xẻ người khác."
    caelen gentle "Ông Dace. Hôm nay ông ấy khen cái bình hoa hai lần. Vì sao?"
    ren normal "Vì ông ấy thích nó?"
    caelen scheming "Vì ông ấy sắp vay tiền. Người ta khen đồ vật khi không dám khen người."
    "Cậu ta giỏi thật. Cậu ta nói về con người như thợ đồng hồ nói về bánh răng: không ác ý, cũng không thương xót."
    ren normal "Ai dạy cậu mấy thứ này?"
    caelen haughty "Bàn ăn. Nếu nhìn ra cha tôi sắp nói gì, tôi có thêm nửa giây để chuẩn bị mặt."
    "Cậu ta lấy bốn quân cờ, xếp thành hàng."
    caelen gentle "Bài hôm nay. Có người lấy trộm ví của Đại úy Holt trong bữa tiệc. Bốn người hầu bàn. Đúng một người trong số họ nói thật."
    "“Orin nói: Bram lấy. Bram nói: Dela lấy. Cass nói: Không phải tôi. Dela nói: Bram nói dối.”"
    caelen "Ai lấy, Ren?"
    menu:
        "Đúng một người nói thật."
        "Orin.":
            jump m1_reading_wrong
        "Bram.":
            jump m1_reading_wrong
        "Cass.":
            jump m1_reading_right
        "Dela.":
            jump m1_reading_wrong

label m1_reading_right:
    ren normal "Cass. Lời Bram và lời Dela ngược nhau, nên người nói thật nằm trong hai người đó. Vậy Cass nói dối."
    caelen gentle "...Anh mất chín giây. Kế toán của cha tôi mất hai phút."
    "Cậu ta trông vui thật sự. Tôi thấy mình đứng thẳng hơn một chút, và ghét việc tôi nhận ra điều đó."
    ren normal "Còn cậu Cass đó thì sao? Người thật ấy."
    caelen haughty "Ai bảo đó là người thật?"
    "Cậu ta trả lời nhanh hơn nửa giây so với bình thường."
    menu:
        "Tôi nên nói gì?"
        "Nói ra: “Cậu trả lời nhanh quá.”":
            $ shift(evidence=1)
            ren normal "Cậu trả lời nhanh quá."
            caelen jealous "..."
            caelen scheming "Học trò giỏi thì phiền thật."
            "Đêm đó tôi hỏi trong bếp. Không ai biết Cass là ai. Có người lau cái đĩa đã sạch thêm ba lần nữa. Tôi ghi tên đó vào mặt trong bao diêm."
        "Giữ lại cho mình, và học thêm mánh này.":
            $ shift(corruption=1)
            "Tôi mỉm cười, cúi đầu, và nhìn vào tay cậu ta. Tay cậu ta đã yên. Cậu ta vừa biết tôi biết."
            "Hóa ra giữ một bí mật cũng cho cảm giác ấm bụng, như rượu."
        "Bỏ qua. Cậu ấy có lý do của cậu ấy.":
            $ shift(devotion=1)
            "Ai cũng có chuyện không muốn kể. Tôi tự nhủ vậy, và thấy mình thật tử tế."
    return

label m1_reading_wrong:
    caelen haughty "Sai. Là Cass. Bram và Dela nói ngược nhau, một trong hai người phải nói thật, thành ra Cass nói dối."
    caelen gentle "Đừng buồn. Anh có tôi mà. Tôi nghĩ hộ anh phần đó."
    $ shift(devotion=1)
    "Câu đó nghe như một lời an ủi. Tôi cất nó đi như một lời an ủi."
    ren awkward "Rồi người ta làm gì Cass?"
    caelen "Đây chỉ là câu đố, Ren."
    "Cậu ta đặt quân cờ thứ ba vào ngăn kéo, tách riêng khỏi ba quân kia."
    return

## Ngày nghỉ: đi quanh dinh thự
label m1_wander:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_foyer with slowfade
    show ren assistant normal at p_mid with dissolve
    "Chủ nhật thứ mười. Caelen đi học bù, Marcus ra ga đón khách. Lần đầu tiên tôi có cả dinh thự cho riêng mình, và ba tiếng đồng hồ."
    "“Không mở cửa nào đang đóng.” Vẫn còn khá nhiều cửa mở."
    $ visits = set()
    $ wander_left = 3
    jump m1_wander_hub

default wander_left = 3

label m1_wander_hub:
    if wander_left <= 0:
        jump m1_wander_end
    scene bg_vane_foyer with dissolve
    menu:
        "Tôi đi đâu? (Còn thời gian cho [wander_left] nơi.)"
        "Thư viện, chỗ chiếc đồng hồ đứng." if "clock" not in visits:
            call m1_w_clock
        "Nhà kính bỏ hoang sau sân." if "cage" not in visits:
            call m1_w_cage
        "Bếp, chỗ những người làm lâu năm." if "kitchen" not in visits:
            call m1_w_kitchen
        "Hành lang chân dung." if "portrait" not in visits:
            call m1_w_portrait
        "Bàn làm việc của Caelen, cửa đang mở." if "desk" not in visits:
            call m1_w_desk
    $ wander_left -= 1
    jump m1_wander_hub

label m1_w_clock:
    $ visits = visits | {"clock"}
    $ knows_time = True
    scene bg_vane_study with dissolve
    "Một chiếc đồng hồ đứng cao hơn tôi, gỗ mun, quả lắc im lìm. Kim chỉ ba giờ mười hai."
    "Mọi thứ trong nhà này đều được lên dây, đánh bóng, tra dầu. Chỉ riêng nó đứng yên. Trên nắp kính không có một hạt bụi. Ngày nào cũng có người lau, và không ai lên dây."
    "Trong tủ kính bên cạnh có một chỗ trống lót nhung, hình tròn, to bằng đồng hồ quả quýt."
    ren normal "Hỏng à?"
    "Tôi nói với một chiếc đồng hồ. Cô hầu đi ngang giật mình, làm rơi khăn."
    "“Không hỏng đâu anh. Cậu chủ dặn không được chỉnh. Từ hồi phu nhân đi.” Rồi cô ấy đỏ mặt, nhặt khăn, và không nói thêm chữ nào."
    return

label m1_w_cage:
    $ visits = visits | {"cage"}
    $ knows_bird = True
    scene bg_vane_courtyard_raid
    show expression Solid("#20304a70")
    with dissolve
    "Nhà kính vỡ mất vài ô. Dây leo khô bám đầy khung sắt. Ở giữa, trên cái bệ đá, là một chiếc lồng chim to như cái tủ."
    "Cửa lồng mở. Bản lề còn mới, có dầu. Ai đó vẫn chăm cho một cánh cửa lồng mở ra được."
    "Trên bệ có một tấm biển đồng nhỏ, nét khắc nguệch ngoạc của trẻ con: “NGÂN”."
    ren normal "Chào Ngân."
    "Gió thổi qua ô kính vỡ, nghe gần giống tiếng chim."
    menu:
        "Trong lồng còn một chiếc lông trắng, khô và giòn."
        "Để yên nó ở đó.":
            "Có những thứ chỉ còn nguyên vì không ai chạm vào. Tôi khép cửa nhà kính lại, không khép cửa lồng."
        "Nhặt lên, mang về cho Caelen.":
            $ shift(devotion=1)
            "Tối đó tôi đặt nó lên bàn cậu ta. Cậu ta nhìn chiếc lông rất lâu, rồi hỏi tôi đã đi bao nhiêu bước từ cổng tới nhà kính."
            "Tôi tưởng cậu ta xúc động. Cậu ta đang tính xem tôi được đi xa tới đâu."
    return

label m1_w_kitchen:
    $ visits = visits | {"kitchen"}
    scene bg_vane_dining with dissolve
    "Bếp nhà Vane to gấp bốn quán ông Hob, và lạnh hơn. Bà bếp trưởng tên Perla, hai mươi năm trong nghề, cầm con dao như cầm bút."
    "Tôi xắn tay rửa giúp bà một chồng nồi. Rửa nồi là thứ tiếng mẹ đẻ của tôi. Đến cái thứ năm thì bà bắt đầu nói."
    "“Cậu là người thứ tư đấy. Trợ lý riêng.”"
    ren normal "Ba người trước đâu rồi ạ?"
    "“Một người chuyển việc. Một người về quê.” Bà lau dao. “Cass thì không chuyển đi đâu cả.”"
    $ shift(evidence=1)
    "Bà đẩy cho tôi một đĩa bánh. Dưới đáy đĩa có dính một mẩu giấy: danh sách ba cái tên, ngày vào và ngày ra. Cả ba đều ra vào thứ Năm."
    "“Ăn đi,” bà nói to. “Gầy thế kia thì làm sao mà chạy.”"
    return

label m1_w_portrait:
    $ visits = visits | {"portrait"}
    $ elise_known = True
    scene bg_vane_foyer with dissolve
    "Hai mươi mốt bức chân dung nhà Vane, ai cũng nhìn xuống. Có một chỗ trống giữa Alden Vane và cậu bé Caelen, giấy dán tường ở đó đậm màu hơn, vuông vức."
    show elise gentle at p_mid, memory with dissolve
    "Tôi lật tấm rèm bên cạnh. Bức tranh bị tháo xuống dựng úp mặt vào tường. Một người phụ nữ lông trắng, mắt vàng, mặc áo khoác lữ hành."
    "Tấm biển đồng: “Elise Aurelia Vane”. Năm sinh. Không có năm mất, chỉ có một vết cạo."
    "Trên ngực áo bà ấy, họa sĩ vẽ rất kỹ một chiếc đồng hồ quả quýt. Và lớp lót áo khoác, chỗ vạt mở, có một đường may lạ: một cái túi giấu trong túi."
    hide elise with dissolve
    "Tôi biết đường may đó. Tôi lớn lên với nó. Đó là mũi khâu của bà tôi."
    return

label m1_w_desk:
    $ visits = visits | {"desk"}
    scene bg_vane_study with dissolve
    "Bàn của Caelen gọn đến mức không giống có người ngồi. Vở bài tập, ba cây bút xếp song song, và một ngăn kéo có ổ khóa chữ bốn vòng."
    "Dưới tập vở là một quyển sổ nhỏ. Tôi chỉ định chỉnh cho nó thẳng hàng. Nó mở ra ở trang có tên tôi."
    letter "R.K. — Dễ áy náy. Không xin tiền. Ngủ ít hơn nếu bị khen trước mặt người khác. Sợ nhất: vô dụng.\nCách giữ: cho anh ta thấy mình cần thiết."
    "Chữ rất đẹp. Có một dòng bị gạch đi, tôi vẫn đọc được: “Mì ngon thật.”"
    menu:
        "Có tiếng xe ngoài cổng."
        "Chép lại trang đó.":
            $ shift(evidence=1, devotion=-1)
            "Tôi chép lên bao diêm, chữ nhỏ như kiến. Đọc lại, tôi thấy nó giống một bản hướng dẫn sử dụng. Tôi là cái máy."
        "Đặt lại đúng chỗ. Học cách cậu ta ghi chép.":
            $ shift(corruption=1)
            "Ba dòng cho một con người. Gọn thật. Tối đó, nằm trong phòng, tôi thử viết ba dòng về Marcus. Rồi về Caelen. Tôi viết khá hơn mình tưởng."
        "Tôi chưa thấy gì hết.":
            $ shift(devotion=1)
            "Tôi khép sổ lại. Ai mà chẳng ghi chú về người mới. Cậu ta chỉ cẩn thận thôi."
    return

label m1_wander_end:
    scene bg_vane_foyer with dissolve
    show marcus stern at p_right
    show ren assistant normal at p_left
    with dissolve
    marcus stern "Cậu nghỉ ngơi thế nào?"
    ren normal "Tôi đi dạo một chút."
    marcus alert "Nhà này rộng. Người ta hay lạc. Lần sau có lạc, hãy lạc về phía bếp."
    if "kitchen" in visits:
        "Ông ấy phủi vụn bánh trên vai áo tôi, rồi đi thẳng."
    else:
        "Tôi không hiểu đó là lời đe dọa hay lời khuyên. Với ông ấy, có lẽ là cùng một thứ."
    return

## Cuối hồi một: cảnh khác nhau theo chỉ số đang trội
label m1_close:
    $ route = dominant()
    if route == "ink":
        jump m1_close_ink
    if route == "page":
        jump m1_close_page

    ## Lệ thuộc
    play music "audio/bgm_velvet.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_foyer with slowfade
    show ren assistant normal at p_left with dissolve
    "Tuần đó Caelen đi thi ở thành phố bên. Bốn ngày. Tôi được nghỉ, có lương, muốn đi đâu thì đi."
    "Ngày đầu, tôi ngủ tới bảy giờ. Ngày thứ hai, tôi dậy lúc năm giờ và đứng ở sảnh, tay cầm khăn, không biết lau gì."
    "Ngày thứ ba, tôi nhìn đồng hồ bốn mươi mốt lần. Tôi biết con số vì tôi đã đếm. Tôi tự hỏi không biết ai rót trà cho cậu ấy, và có đúng nhiệt độ không."
    show marcus stern at p_right with dissolve
    marcus stern "Cậu không về thăm nhà à?"
    ren normal "Lỡ cậu ấy về sớm thì sao."
    marcus alert "Cậu ấy đi bốn ngày, Kade. Cậu ấy nói là bốn ngày thì sẽ là bốn ngày."
    ren tired "Tôi biết. Nhưng lỡ."
    "Marcus nhìn tôi như người ta nhìn một cái cây mọc nghiêng: chưa đổ, nhưng đã biết nó sẽ đổ về phía nào."
    show caelen uniform gentle at p_mid with dissolve
    "Đúng ngày thứ tư, xe về. Cậu ta bước xuống, nhìn đồng hồ của mình, rồi nhìn tôi đứng sẵn ở bậc thềm."
    caelen gentle "Tôi biết anh sẽ đợi mà."
    menu:
        "Tôi thấy nhẹ cả người, như vừa được cho phép thở."
        "“Tôi luôn ở đây, thưa cậu.”":
            $ shift(devotion=2)
            "Tôi nói “luôn”. Tôi mới làm ở đây hơn ba tháng."
        "“Tôi đứng đây vì không biết đi đâu. Chuyện đó không ổn.”":
            $ shift(devotion=-2)
            ren tired "Tôi đứng đây vì không biết đi đâu khác. Tôi nghĩ chuyện đó không ổn, Caelen."
            caelen haughty "...Anh mệt rồi. Đi nghỉ đi."
            "Tôi bắt xe về thăm bà ngay chiều đó. Đi được nửa đường mới thấy tay mình cứ sờ vào túi áo, tìm chiếc đồng hồ."
    return

label m1_close_ink:
    play music "audio/bgm_dread.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_dining with slowfade
    show ren assistant numb at p_left
    show mob crowd at p_right
    with dissolve
    "Buổi tiệc tháng đó, một người buôn vải tên Pell từ chối gia hạn hợp đồng cho nhà Vane. Caelen nhìn tôi, nhướng mày. Một bài kiểm tra."
    "Tôi rót rượu và nhìn tay Pell. Ông ta xoay nhẫn cưới. Mỗi lần có cô nào cười, ông ta lại che nó đi."
    "Tôi cúi xuống bên tai ông ta, giọng rất lịch sự."
    ren numb "Thưa ông Pell, phu nhân vừa gọi tới hỏi giờ ông về. Tôi nên trả lời rằng ông đang ở đâu ạ?"
    "Không có cuộc gọi nào cả. Mặt ông ta mất màu từ cằm lên trán."
    "Hợp đồng được ký trước món tráng miệng."
    hide mob
    show caelen uniform scheming at p_right
    with dissolve
    caelen scheming "Tôi có dạy anh câu đó đâu."
    ren numb "Không. Tôi tự nghĩ ra."
    menu:
        "Tim tôi đập nhanh. Tôi tưởng là vì xấu hổ."
        "Thừa nhận: tôi thích cảm giác đó.":
            $ shift(corruption=2)
            ren numb "Nó dễ. Tôi không ngờ là dễ thế."
            caelen gentle "Khó là lần đầu thôi, người ta hay nói vậy. Tôi thì thấy lần đầu cũng chẳng khó."
            "Chúng tôi cụng ly. Nước táo của cậu ta, rượu thừa của tôi."
        "Sáng hôm sau, đi tìm ông Pell để xin lỗi.":
            $ shift(corruption=-1)
            scene bg_vane_foyer with dissolve
            "Pell không chịu gặp tôi. Người gác cửa chuyển lời: “Bảo con chó nhà Vane rằng tôi đã trả đủ rồi.”"
            "Tôi đứng ngoài cổng nhà người ta, mặc áo đẹp, và lần đầu tiên thấy mình qua mắt người khác."
    return

label m1_close_page:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_ren_quarters with slowfade
    show ren assistant normal at p_mid with dissolve
    "Đêm đó tôi xếp mọi thứ lên giường. Bao diêm. Bản sao hợp đồng. Vài mẩu giấy. Tôi không gọi đó là chứng cứ. Tôi gọi đó là “những chỗ không khớp”."
    "Lô hàng tháng Ba trễ vì một cơn bão không có thật. Ba người trợ lý trước, đều nghỉ vào thứ Năm. Một cái tên, Cass, mà ai nghe cũng lau đĩa."
    "Tôi từng khuân hàng mười năm. Nếu một thùng ghi hai mươi cân mà nhấc lên thấy ba mươi, thì trong đó có thứ gì không ghi trên nhãn. Căn nhà này nặng hơn cái nhãn của nó nhiều."
    menu:
        "Giấu ở đâu?"
        "Trong nhà: dưới ván sàn, nơi tôi với tới được.":
            $ shift(evidence=1)
            "Tấm ván thứ ba từ cửa sổ. Tôi ghi thêm hai dòng rồi mới đậy lại. Đêm nào tôi cũng nghe thấy nó, như nghe một cái răng đau."
        "Gửi ra ngoài: giao cho ông Hob cất.":
            $ shift(evidence=2, devotion=-1)
            scene bg_diner_night with dissolve
            show hob calm at p_right
            show ren assistant normal at p_left
            with dissolve
            hob calm "Cái gì đây?"
            ren normal "Công thức nấu nước dùng."
            hob calm "Cậu nấu nước dùng dở lắm, Ren."
            "Ông cất nó dưới đáy thùng muối, chỗ ông cất tiền thuế và tấm ảnh vợ. Ông không hỏi thêm. Có những người thương mình bằng cách không hỏi."
    return
