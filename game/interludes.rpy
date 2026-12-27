## CÁC CHƯƠNG XEN ##############################################################

## Hồi 1: đêm đầu tiên ở dinh thự
label x_first_night:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_ren_quarters with slowfade
    show ren work tired at p_left with dissolve
    "Đêm đầu tiên ở dinh thự Vane, tôi không ngủ được vì yên quá. Ở khu cảng, đêm có tiếng còi tàu, tiếng cãi nhau, tiếng mèo hoang. Ở đây chỉ có tiếng tường dày."
    "Tôi mang theo một cái túi. Hai cái áo, bàn chải, tấm ảnh bà, cuộn gạc còn một nửa. Đặt lên cái giường rộng như bến đỗ, trông chúng như đồ người khác bỏ quên."
    "Trong ngăn kéo tủ đầu giường có sẵn mọi thứ: xà phòng, dao cạo, tất đúng cỡ. Có cả loại thuốc xoa lưng tôi vẫn mua ở tiệm góc phố, cái loại rẻ tiền có hình con gấu."
    "Tôi chưa từng kể với ai trong nhà này là tôi đau lưng."
    menu:
        "Tuýp thuốc con gấu nằm ngay ngắn trong ngăn kéo."
        "Cảm động. Có người đã để ý tới mình.":
            $ shift(devotion=1)
            "Hồi nhỏ, chỉ có bà để ý khi tôi đi khập khiễng. Tôi bôi thuốc, và nằm nghĩ rằng có lẽ người giàu tử tế theo cách kỹ lưỡng hơn."
        "Rợn người. Họ biết từ đâu?":
            $ shift(evidence=1)
            "Tôi lật tuýp thuốc. Tem giá của đúng cái tiệm góc phố, ngày mua là ba ngày sau đêm mưa. Ba ngày. Khi đó bà tôi vẫn còn khỏe."
            "Tôi gỡ cái tem, dán vào mặt trong của ví."
    play sound "audio/sfx_door.wav" volume .4
    "Nửa đêm, tay nắm cửa xoay nhẹ. Không ai vào. Chỉ là có người thử xem cửa có khóa không. Tôi nằm nhìn nó xoay về chỗ cũ."
    show marcus stern at p_right with dissolve
    "Sáng ra tôi hỏi Marcus."
    marcus stern "Đêm nào tôi cũng kiểm tra tất cả các cửa. Ba mươi bốn cánh."
    ren normal "Để chắc là chúng đã khóa ạ?"
    marcus alert "Để biết cái nào không."
    "Ông rót cho tôi ly cà phê, đen, hai đường, đúng kiểu tôi uống. Lần này tôi không hỏi làm sao ông biết. Tôi chỉ uống. Người ta quen với mọi thứ nhanh lắm, nhất là với những thứ dễ chịu."
    return

## Hồi 1: buổi dạ hội của Học viện
label x_gala:
    play music "audio/bgm_velvet.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_dining with slowfade
    show mob crowd at p_right
    show ren assistant awkward at p_left
    with dissolve
    "Mùa thu, Học viện Aurelia tổ chức dạ hội gây quỹ. Các gia đình tới để khoe con. Caelen tới một mình, tức là tới với tôi."
    "Tôi đứng cách cậu ta hai bước và đếm. Trong một giờ có hai mươi bảy người bắt chuyện với cậu ta. Không ai hỏi cậu ta một câu nào không liên quan tới cha cậu ta."
    show caelen uniform haughty at p_mid with dissolve
    "Cậu ta nói chuyện như người gảy đàn. Nghiêng đầu với người này, hạ giọng với người kia. Khi người ta quay đi, nụ cười tắt gọn, như có công tắc."
    khach "Vane! Nghe nói cậu lại thay người hầu. Người này xài được bao lâu?"
    "Một cậu cáo đỏ, cùng khóa. Ba cậu nữa đứng cười phía sau. Một cậu cố ý làm đổ ly rượu lên giày tôi."
    khach "Lau đi chứ. Cậu ấy trả tiền cho anh để làm gì?"
    "Tôi nhìn xuống đôi giày. Rồi nhìn Caelen. Mặt cậu ta không đổi, nhưng ngón cái đang ấn vào lòng bàn tay."
    menu:
        "Cả nhóm chờ xem."
        "Cúi xuống lau. Không để cậu ấy khó xử.":
            $ shift(devotion=1)
            "Tôi quỳ một gối, rút khăn. Tiếng cười rơi xuống lưng tôi, nhẹ như giấy vụn."
            "Trên xe về, Caelen im lặng. Tuần sau, cậu cáo đỏ bị đuổi học vì một bài thi gian lận mà cậu ta không làm. Caelen không kể. Cậu ta chỉ hỏi giày tôi đã khô chưa."
            "Lẽ ra tôi phải thấy sợ. Tôi thấy được bênh vực."
        "“Rượu này giá bốn mươi đồng một ly. Cậu đổ, cậu trả.”":
            $ shift(marcus_trust=1)
            ren normal "Rượu này giá bốn mươi đồng một ly. Thảm này giá hai nghìn. Cậu tên gì để tôi ghi hóa đơn gửi về nhà?"
            "Mặt cậu cáo dài ra. Mấy cậu phía sau bỗng thấy trần nhà rất thú vị. Ở quán ông Hob, tôi từng nói đúng câu đó với một tay lái xe tải nặng gấp ba cậu ta."
            show caelen uniform gentle at p_mid
            caelen gentle "...Anh vừa đòi tiền con trai Bộ trưởng Tài chính."
            ren awkward "Tôi nên xin lỗi à?"
            show caelen uniform smile
            "Cậu ta cười thành tiếng. Tiếng cười vỡ ra, cao quá, trẻ quá, và cậu ta vội đưa tay lên che miệng, như lỡ làm rơi thứ gì."
        "Quan sát tay chúng, rồi nói khẽ vào tai đứa cầm đầu.":
            $ shift(corruption=1)
            "Tay cậu cáo có vệt mực xanh ở mặt trong cổ tay áo. Chữ rất nhỏ. Công thức."
            ren numb "Thưa cậu, vệt mực ở tay áo. Trước kỳ thi thứ Hai, cậu nên giặt nó đi."
            "Cậu ta tái mặt, tự rút khăn ra, cúi xuống, và lau giày cho tôi. Trước mặt mọi người. Tôi để cho cậu ta lau xong."
    scene bg_vane_foyer with dissolve
    show caelen uniform hurt at p_right
    show ren assistant normal at p_left
    with dissolve
    "Khuya, trước khi lên lầu, Caelen dừng ở bậc thang thứ ba."
    caelen remorse "Hồi nhỏ mẹ tôi hay tới mấy buổi như vậy. Bà đứng ở góc, nhìn tôi, và gõ hai cái lên mặt đồng hồ khi nào tới giờ được về."
    caelen "Tôi vẫn hay nhìn vào góc phòng."
    "Rồi cậu ta đi lên, và tới sáng thì câu đó không còn tồn tại nữa. Tôi thử nhắc lại một lần. Cậu ta hỏi tôi có ngủ đủ không."
    return

## Hồi 2: em gái của Cass
label x_cass:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_foyer with slowfade
    show marcus stern at p_right
    show ren assistant normal at p_left
    with dissolve
    "Một buổi chiều có người bấm chuông cổng phụ. Một cô gái, áo mưa vá, tay cầm một chồng thư buộc dây."
    marcus stern "Cô ấy tới mỗi tháng. Cô ấy tên Nell. Cậu ra bảo là không có ai tên đó ở đây."
    ren normal "Không có ai tên gì ạ?"
    marcus alert "Cass Lindqvist."
    "Ông nói cái tên đầy đủ. Ông không cần phải nói. Tôi nghĩ ông cố ý."
    scene bg_vane_courtyard_raid with dissolve
    show expression Solid("#20304a60") as daytint
    show ren assistant normal at p_mid with dissolve
    "Cô ấy cao tới vai tôi. Cô ấy nhìn áo tôi trước, rồi mới nhìn mặt."
    "“Áo đó của anh tôi,” cô ấy nói. “Tôi thêu tên anh ấy ở mép trong tay trái. Chắc họ tháo ra rồi.”"
    "Tôi lật tay áo. Còn lại bốn vết kim, và một sợi chỉ xanh."
    "“Tôi viết thư mỗi tuần. Người ta trả lời hộ: ‘Cass bận, Cass khỏe.’ Anh tôi viết sai chính tả từ hồi năm tuổi. Mấy lá thư này không sai chữ nào hết.”"
    menu:
        "Nell chờ. Camera trên cột cổng quay chậm về phía chúng tôi."
        "Làm theo lệnh: “Không có ai tên đó ở đây.”":
            $ shift(corruption=1, devotion=1)
            ren numb "Không có ai tên đó ở đây, thưa cô."
            "Cô ấy gật đầu, như đã nghe câu đó nhiều lần. Rồi cô ấy hỏi: “Còn anh, anh có em gái không?” Tôi bảo không. “Vậy thì ai sẽ tới hỏi anh?”"
            "Cô ấy đi. Câu hỏi thì ở lại."
        "Cắt sợi chỉ xanh đưa cho cô ấy, và nói sự thật nhỏ nhất.":
            $ shift(evidence=2, devotion=-1)
            ren tired "Tôi chưa gặp anh ấy. Nhưng cái áo này được sửa vai. Người ta không sửa áo của một người sắp quay lại."
            "Cô ấy cuộn sợi chỉ quanh ngón tay, chặt tới mức đầu ngón trắng ra. Rồi cô ấy đưa tôi cả chồng thư."
            "“Cầm đi. Có con dấu bưu điện của nhà này trên từng cái. Để ở chỗ tôi thì chỉ là giấy ướt.”"
        "Bảo cô ấy đừng tới nữa, vì an toàn của cô ấy.":
            $ shift(devotion=1)
            ren normal "Cô đừng tới đây nữa. Không an toàn đâu. Tôi nói vì lo cho cô."
            "Cô ấy nhìn tôi một lúc lâu. “Anh nói giống y như trong thư,” cô ấy nói."
            "Tôi quay vào, và trên đường qua sân mới nhận ra tôi đã học câu đó từ ai."
    hide daytint
    scene bg_vane_dining with dissolve
    show caelen uniform gentle at p_right
    show ren assistant normal at p_left
    with dissolve
    caelen gentle "Có khách à?"
    ren normal "Một người hỏi đường, thưa cậu."
    caelen haughty "Cô ấy lại bảo anh cô ấy viết sai chính tả chứ gì. Tôi đã nhắc bên thư ký rồi. Phải để lại vài lỗi."
    "Cậu ta nói câu đó trong khi phết bơ lên bánh mì. Đến khi đặt dao xuống, cậu ta mới nhận ra mình vừa nói thành tiếng. Hai chúng tôi nhìn con dao phết bơ."
    caelen remorse "Cass đã định bán lịch trình của tôi. Người ta suýt bắt được tôi trên đường đi học. Tôi chỉ báo cho cha tôi. Tôi chỉ... báo thôi."
    ren tired "Rồi sao nữa?"
    caelen "Rồi tôi thôi hỏi."
    "Cậu ta đẩy đĩa ra. Đó là lần đầu tôi thấy cậu ta bỏ dở bữa ăn. Ba giây sau, cậu ta hỏi lịch ngày mai, giọng phẳng như mặt bàn."
    return

## Hồi 2: bão tuyết, trò chơi "sự thật hoặc trà"
label x_storm:
    play music "audio/bgm_theme.wav" if_changed
    scene bg_private_suite with slowfade
    "Tháng Giêng có một trận bão tuyết làm đứt đường dây. Cả dinh thự lạnh dần từ ngoài vào trong. Người làm được cho về sớm. Marcus kẹt ở dưới phố. Trong nhà còn hai người và một cái lò sưởi."
    show ren assistant normal at p_left
    show caelen uniform haughty at p_right
    with dissolve
    caelen haughty "Máy phát dự phòng ở cuối hành lang. Anh sửa được không?"
    ren normal "Tôi sửa mái nhà. Máy phát thì tôi biết đá vào nó."
    caelen "Vậy đá đi."
    window hide
    $ ok = play_puzzle("puzzle_runes", title="Máy phát dự phòng", goal="Bảng phù văn chập chờn. Chạm một ô đổi cả các ô kề. Thắp sáng cả chín ô để máy chạy.",
        start=[True, False, True, True, False, False, False, False, False], hint="Ba lần chạm là đủ: hai góc đối nhau (trên trái, dưới phải), và ô ngay dưới góc trên trái.")
    if ok:
        "Máy ho lên ba tiếng rồi chạy. Đèn vàng tỏa ra dọc hành lang, từng ngọn một. Caelen, vẫn trùm chăn, vỗ tay hai cái, rất trang trọng."
        $ shift(marcus_trust=1)
    else:
        "Máy không chạy. Tôi đá nó thật. Nó vẫn không chạy. Chúng tôi kéo hết nến trong nhà ra trước lò sưởi, trông như đang cúng ai."
        $ shift(devotion=1)
    "Cậu ta bày ra một trò chơi. Mỗi người hỏi một câu. Hoặc nói thật, hoặc uống một ngụm trà nguội của Marcus. Trà nguội của Marcus đắng như vỏ cây."
    caelen gentle "Tôi hỏi trước. Lúc ký hợp đồng, anh ghét tôi bao nhiêu phần?"
    menu:
        "Lửa nổ lách tách."
        "“Không phần nào. Tôi biết ơn.”":
            $ shift(devotion=1)
            caelen scheming "Uống đi. Nói dối cũng phải uống."
            "Tôi thề là tôi nói thật. Cậu ta cứ đẩy ly tới. Tôi uống, và đến ngụm thứ hai thì tôi không chắc nữa."
        "“Chừng ba phần. Phần còn lại tôi đang mổ tim.”":
            $ shift(devotion=-1)
            caelen gentle "Ba phần. Ít hơn tôi tính."
            "Cậu ta trông hài lòng một cách lạ lùng, như người mua hàng gặp cái giá thật."
        "Uống trà. Không trả lời.":
            $ shift(evidence=1)
            "Tôi uống. Đắng kinh khủng. Cậu ta gật đầu, và tôi hiểu là mình vừa trả lời rồi."
    "Tới lượt tôi hỏi."
    menu:
        "Tôi muốn biết gì ở cậu ta?"
        "“Cậu có bao giờ nói thật mà không tính trước không?”":
            caelen remorse "Có. Một lần. Tôi nói với mẹ là tôi không thích cái áo len bà đan. Hai hôm sau bà đi."
            caelen haughty "Từ đó tôi tính trước."
            "Cậu ta uống trà, dù đã trả lời. Có lẽ cậu ta chỉ muốn che mặt."
            $ elise_known = True
        "“Nếu không phải là Vane, cậu sẽ làm gì?”":
            caelen smile "Tôi muốn làm người trông đồng hồ ở nhà ga. Có người như vậy thật đấy. Mỗi sáng họ trèo lên chỉnh kim cho đúng, để người ta không lỡ tàu."
            ren normal "Cậu nghĩ ra lâu chưa?"
            caelen "Từ năm sáu tuổi. Đừng kể với ai. Tôi sẽ phải mua cái nhà ga."
            $ shift(devotion=1)
        "“Người ta sợ cậu ở điểm nào nhất?”":
            $ shift(corruption=1)
            caelen scheming "Ở chỗ tôi luôn cho họ chọn. Người bị ép thì sẽ có ngày cắn lại. Người tự chọn thì chỉ cắn chính mình."
            "Cậu ta nói vậy bằng giọng của một người giảng bài. Tôi thuộc nó ngay lần đầu, như thuộc một công thức nấu ăn."
    "Gần sáng, bão ngớt. Cậu ta ngủ gục trên ghế, cằm chạm ngực. Tôi thêm củi. Tuyết dày tới bậu cửa, và cổng dinh thự biến mất dưới một màu trắng phẳng lì."
    "Trong khoảng một giờ, không có cổng nào hết. Tôi có thể đi thẳng ra ngoài. Tôi đã nghĩ tới việc đó, rất rõ. Rồi tôi nghĩ: cậu ta sẽ lạnh."
    if devotion >= 6:
        "Tới khi mặt trời lên, tôi vẫn đang canh lò. Tôi không nhớ là đã có ai bảo mình canh."
    else:
        "Tôi ở lại. Tôi muốn ghi rõ ra đây: đêm đó tôi ở lại vì củi, vì bão, vì con đường dài mười một cây số. Tôi chọn. Đó là lần cuối cùng tôi chắc chắn được như thế."
    return

## Hồi 3: lễ tưởng niệm ở bến số chín
label x_memorial:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_dock_morning with slowfade
    show ren work tired at p_mid with dissolve
    "Người ta thả hoa giấy ở bến số chín vào sáng thứ Ba. Công ty gọi đó là “sự cố thiết bị”. Mỗi gia đình được một phong bì và một tờ giấy phải ký."
    if niko_safe:
        "Bốn cái tên. Tôi đếm hai lần. Trong đầu tôi cứ có năm. Tôi biết cái thứ năm là ai, và biết vì sao nó không có ở đó, và tôi phải ngồi xuống một lúc."
    else:
        "Năm cái tên. Cái cuối cùng viết nắn nót hơn, vì có người đã xin được tự tay viết: Niko. Mười chín tuổi. Bên cạnh là hình một con thuyền không buồm."
        if niko_met:
            "Tôi có trong ví một tờ giấy ghi “Cổ đông” hoặc “Cố vấn”, tôi không còn nhớ là cái nào. Tôi không dám mở ra xem."
    "Tôi mặc áo cũ để không ai nhận ra áo mới. Vẫn có người nhận ra."
    "Một bà cụ bán cá, người vẫn hay để phần cho tôi mấy con cá vụn hồi trước, bước tới, nhìn tôi, rồi nhìn sợi dây vàng lòi ra ở túi áo khoác."
    "“Đẹp nhỉ,” bà nói. “Nặng bao nhiêu? Tôi cân cá cả đời, tôi đoán được đấy.”"
    "Bà đặt tay lên nó, cân thử, rồi buông ra."
    if niko_safe:
        "“Bốn đứa.”"
    else:
        "“Năm đứa.”"
    menu:
        "Tờ giấy phải ký được chuyền tay. Dòng cuối: “Gia đình cam kết không khiếu nại.”"
        "Nói nhỏ với từng nhà: đừng ký.":
            $ shift(evidence=2, devotion=-1)
            "Tôi đi dọc hàng người, cúi đầu, nói mỗi người một câu. “Bác đừng ký. Để dành chữ ký đó. Sẽ có lúc cần.” Ba nhà không ký. Một nhà ký vì con út đang ốm. Tôi không trách được."
        "Đưa tiền. Tất cả những gì tôi có.":
            $ shift(corruption=-1)
            "Tôi có ba trăm bốn mươi. Bà cụ nhận, đếm, rồi trả lại tôi bốn đồng. “Giữ lấy ăn mì,” bà nói. “Cháu ngày trước hay ăn mì mà.”"
        "Đứng xa. Tôi ở đây với tư cách người ký nhận.":
            $ shift(corruption=1, devotion=1)
            "Tôi đứng sau một cái cột và xem hoa giấy trôi. Có một bông tấp vào chân cột, ngay dưới chân tôi, xoay vòng vòng, không chịu đi."
    if tomas_helped:
        "Trên chiếc cột gần nhất, có ai dùng phấn ghi một dòng: “Bảng lương tháng Tư, tháng Năm, tháng Sáu.” Không có chữ ký. Tôi biết nét chữ của Tomas."
    "Khi tôi về, đôi giày dính đầy bùn. Marcus nhìn giày, không nói gì, rồi tự tay lau nó. Lau rất lâu. Bùn bến số chín có lẫn những hạt sáng nhỏ xíu, phải lấy từng hạt bằng nhíp."
    return

## Hồi 3: ba ngày trong phòng khóa, và tiếng gõ từ bức tường
label x_wall:
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene bg_ren_quarters with slowfade
    show ren wounded tired at p_mid with dissolve
    "Ba ngày không ai mở cửa. Khay thức ăn đi vào dưới khe, khay rỗng đi ra. Tôi tập đếm lại những thứ chắc chắn: bốn bức tường, một cửa sổ, sáu song sắt, bà tôi, ông Hob, bốn đồng."
    "Đêm thứ hai, bức tường phía bắc gõ."
    "Không phải ống nước. Ống nước không biết dừng để đợi trả lời. Hồi nhỏ, tôi với lũ trẻ ở cảng có một cái bảng chữ gõ lên thân tàu. Người lớn ở bến dạy nhau từ thời đình công. Ai làm cảng cũng biết."
    "Hai mươi chữ, bốn hàng, mỗi hàng năm chữ. Gõ số hàng trước, số cột sau."
    letter "1:  A  B  C  D  E\n2:  G  H  I  K  L\n3:  M  N  O  P  Q\n4:  R  S  T  U  V"
    "Bên kia gõ: bốn, hai. Nghỉ. Ba, ba. Nghỉ. Ba, hai. Nghỉ. Hai, một."
    window hide
    $ ok = play_puzzle("puzzle_word", title="Tiếng gõ từ bức tường", goal="4-2    ·    3-3    ·    3-2    ·    2-1\n\nHàng 1: A B C D E      Hàng 2: G H I K L      Hàng 3: M N O P Q      Hàng 4: R S T U V",
        wheels=["RTSUV", "MAIOE", "PNHMK", "LBHGC"], answer="SONG", hint="Số đầu là hàng, số sau là cột. 4-2 là hàng bốn, chữ thứ hai.")
    if ok:
        $ shift(evidence=2)
        "S. O. N. G. {i}Sống.{/i}"
        "Tôi áp tay lên tường. Có người còn sống ở phía bên kia. Tôi gõ lại, vụng về, sai hai lần: {i}TEN?{/i}"
        "Phải tới gần sáng, tôi mới nhận đủ câu trả lời. {i}REEVE. ALDOUS. VO TOI TEN LENA.{/i}"
        "Người đàn ông dưới hầm đêm cúp điện. Chúng tôi gõ cho nhau suốt hai đêm. Anh ta kể tên tất cả những người đã ở phòng đó trước mình. Mười chín cái tên. Tôi học thuộc theo nhịp gõ, và tới giờ vẫn không đọc chúng theo nhịp nào khác được."
        "Đêm thứ ba, bức tường im. Có tiếng xe rời cổng. Tôi gõ tới khi đốt tay rớm máu."
    else:
        "Tôi không ghép được. Tôi gõ bừa lại vài tiếng, để người đó biết có ai ở đây. Bên kia gõ nhanh hơn, vui mừng, rồi chậm dần, rồi thôi."
        $ shift(devotion=1)
        "Tôi không bao giờ biết anh ta đã muốn nói gì. Đó là một kiểu khóa khác mà tôi chưa có tên gọi."
    menu:
        "Sáng ngày thứ tư, cửa mở. Caelen đứng đó, mang theo cháo."
        "“Cảm ơn cậu.”":
            $ shift(devotion=1)
            "Tôi nói cảm ơn vì người ta đã mở cánh cửa mà người ta khóa. Tôi nghe thấy điều đó. Cháo vẫn rất ngon."
        "“Ở phòng bên cạnh là ai?”":
            $ shift(evidence=1, devotion=-1)
            caelen hurt "...Không có phòng nào bên cạnh cả."
            "Tay cậu ta không chạm cổ áo. Cậu ta tin thật. Người ta đã không nói cho cậu ta biết. Trong nhà này, đến cả người cầm chìa cũng bị nhốt ở ngoài một cánh cửa nào đó."
        "Ăn cháo. Nhẩm xem ai có chìa phòng bên cạnh.":
            $ shift(corruption=1)
            "Alden, Marcus, đội trưởng gác. Ba người. Trong ba người đó, chỉ có một người thích uống rượu vào thứ Năm. Tôi cất thông tin này vào chỗ dễ lấy."
    return

## Hồi 4: Caelen muốn ra phố
label x_city:
    play music "audio/bgm_warm.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_foyer with slowfade
    show caelen uniform haughty at p_right
    show ren wounded normal at p_left
    with dissolve
    "Sáng Chủ nhật của tuần cuối cùng, Caelen đứng ở sảnh, mặc áo khoác, hai tay đút túi, trông như người đi thi."
    caelen haughty "Tôi muốn đi xe điện."
    ren normal "Cậu có sáu chiếc xe hơi."
    caelen "Tôi biết mình có gì. Tôi muốn đi xe điện. Trả tiền vé. Đứng."
    scene bg_skyline_dawn with slowfade
    show caelen uniform gentle at p_right
    show ren work normal at p_left
    with dissolve
    "Cậu ta đưa cho người soát vé một tờ một nghìn. Người soát vé cười tới mức phải vịn vào thành xe. Tôi trả hai vé, sáu xu."
    "Không ai trên xe biết cậu ta là ai. Một đứa bé kéo đuôi cậu ta. Một ông lão nhường ghế cho cậu ta vì thấy “cậu nhóc xanh xao quá”. Cậu ta ngồi xuống, lưng thẳng đơ, vẻ mặt như đang bị bắt cóc một cách dễ chịu."
    caelen gentle "Người ta cho tôi ngồi. Họ muốn gì?"
    ren normal "Muốn cậu ngồi."
    "Cậu ta nghĩ về chuyện đó suốt ba trạm."
    "Chúng tôi ăn bắp nướng. Cậu ta bị bỏng lưỡi. Chúng tôi nhìn người ta chỉnh cái đồng hồ lớn ở nhà ga, một người phụ nữ mập mạp buộc dây quanh eo, vừa huýt sáo vừa vặn cờ lê."
    if watch_open or elise_known:
        caelen remorse "Lần cuối tôi tới đây là để hỏi về chuyến ba giờ bốn mươi. Người bán vé bảo đêm đó không ai lên tàu. Tôi về nhà và quyết định là ông ta nhớ nhầm."
        ren tired "Cậu biết từ lúc đó rồi."
        caelen remorse "Tôi biết cách không biết. Tôi giỏi việc đó lắm."
    else:
        caelen hurt "Lần cuối tôi tới đây, tôi còn phải kiễng chân mới thấy quầy vé. Tôi không nhớ mình tới làm gì."
        "Tay cậu ta chạm cổ áo khi nói câu đó. Đây là lần đầu tiên tôi bắt gặp cậu ta nói dối một cách vụng về."
    menu:
        "Chuyến xe về dinh thự tới. Cửa mở. Cậu ta không nhúc nhích."
        "“Để chuyến sau cũng được.”":
            $ shift(devotion=1)
            show caelen uniform smile with dissolve
            "Chúng tôi để lỡ ba chuyến. Cậu ta đếm người lên, người xuống, và không ghi chú gì về ai."
            "Trong một buổi chiều, tôi quên mất là mình đang nợ. Tôi nói ra ở đây vì phải công bằng: những lúc như thế có thật. Chính vì chúng có thật nên sợi xích mới giữ được lâu đến vậy."
        "“Cậu cứ đi đi. Tôi sẽ nói là lạc mất cậu.”":
            $ shift(marcus_trust=1, devotion=-1)
            ren normal "Tàu đi hướng nam lúc bốn giờ. Tôi sẽ nói là lạc mất cậu trong đám đông. Tôi khai dở lắm, họ sẽ tin."
            "Cậu ta nhìn bảng giờ tàu. Tôi thấy cổ họng cậu ta nuốt xuống."
            caelen hurt "Họ sẽ làm gì anh?"
            "Rồi cậu ta bước lên xe điện, chiếc xe đi về nhà. Tôi mất cả tối để hiểu đó là lần đầu cậu ta chọn một thứ có hại cho mình để tránh cho người khác. Cậu ta làm rất dở. Cậu ta không nói là mình vừa làm."
        "“Lên xe đi. Cha cậu sẽ hỏi.”":
            $ shift(corruption=1)
            ren numb "Lên xe đi. Cha cậu sẽ hỏi. Tôi chỉ lo cho cậu thôi."
            "Mặt cậu ta khép lại, gọn như nắp hộp. Cậu ta nhận ra câu đó. Tất nhiên rồi. Nó là của cậu ta."
    scene bg_vane_foyer with dissolve
    "Tối đó có một cuống vé xe điện, giá ba xu, được ép phẳng dưới lớp kính bàn làm việc của cậu ta. Cạnh bằng khen. Cạnh ảnh chụp cùng ông Thị trưởng."
    return

## Hồi 4: căn hầm trong lúc cháy
label x_cellar:
    play music "audio/bgm_raid.wav" if_changed
    scene bg_basement_dark with slowfade
    show ren wounded panic at p_left with dissolve
    "Trên đường tới thư phòng, tôi nghe tiếng đập cửa dưới chân cầu thang. Nhiều tiếng, chồng lên nhau."
    "Dưới hầm còn người. Khi hàng rào sập, khóa phù văn tự chuyển sang chế độ khẩn cấp, tức là khóa tất cả lại."
    menu:
        "Khói xuống thấp dần. Ở trên kia, Caelen cũng đang gọi."
        "Xuống mở khóa trước.":
            window hide
            $ ok = play_puzzle("puzzle_runes", title="Khóa khẩn cấp", goal="Chạm một ô đổi cả các ô kề. Thắp sáng cả chín ô để mở tất cả các phòng giam.",
                start=[True, True, False, False, False, True, True, False, False], hint="Năm lần chạm: ô giữa, ô ngay trên nó, ô bên trái nó, và hai góc dưới.")
            if ok:
                $ shift(evidence=2, marcus_trust=1)
                "Chín ô sáng cùng lúc. Bảy cánh cửa bật mở. Bảy người, gầy, nheo mắt, lấy tay áo che miệng."
                "Người cuối cùng dừng trước mặt tôi, giơ tay gõ lên khung cửa: bốn hai, ba ba, ba hai, hai một. Rồi chạy."
                "Tôi không có thời gian để khóc. Tôi ghi nợ lại, và về sau đã trả đủ."
            else:
                "Ô nào tôi chạm cũng đổi sai. Khói vào mắt. Cuối cùng tôi dùng vai. Tôi húc cánh cửa mười một lần, bản lề nó chịu thua trước xương tôi một chút."
                $ shift(marcus_trust=1)
                "Bốn người ra được. Ba phòng cuối hành lang không ai trả lời. Tôi gõ. Tôi đợi. Tôi phải đi."
        "Lên chỗ Caelen. Cậu ấy đang gọi.":
            $ shift(devotion=2)
            "Tôi chạy lên. Tiếng đập cửa đuổi theo tôi suốt mười hai bậc thang. Tới bậc thứ mười ba thì nhỏ dần, hoặc tôi đã học được cách không nghe thấy."
            "Sau này báo đăng là có người đã phá cửa hầm kịp lúc. Marcus, với một cánh tay. Ông không nhắc chuyện đó với tôi."
        "Đếm: bảy người dưới đó biết mặt tôi. Đi tiếp.":
            $ shift(corruption=2)
            "Bảy người, bảy lời khai. Tôi tính xong trước khi kịp thấy xấu hổ vì đã tính. Tôi đi tiếp."
            "Về sau tôi biết họ thoát được, nhờ Marcus. Tôi thở ra, và không chắc hơi thở đó là nhẹ nhõm hay lo lắng."
    return
