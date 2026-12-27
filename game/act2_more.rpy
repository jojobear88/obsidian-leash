## HỒI 2 — phần mở rộng #######################################################

## Thăm bà ở viện dưỡng lão
label m2_grandma:
    play music "audio/bgm_warm.wav" fadeout 1.5 fadein 1.5
    scene bg_care_home with slowfade
    show ren assistant normal at p_left with dissolve
    "Viện dưỡng lão trên đồi có vườn thật, y tá riêng thật, và một quyển sổ đăng ký khách thăm phải ghi rõ giờ vào, giờ ra."
    show ba gentle at p_right with dissolve
    "Bà tôi ngồi bên cửa kính, đắp cái chăn đắt hơn cả căn nhà cũ. Bà trông khỏe hơn. Bà cũng trông như khách."
    ba worry "Con mặc gì thế này?"
    ren awkward "Đồng phục ạ."
    "Bà lật cổ áo tôi, xem đường may. Ngón tay bà dừng lại rất lâu."
    ba stern "Áo này may cho người khác, rồi sửa lại. Vai cũ hẹp hơn. Con nhìn này, còn vết kim."
    ren normal "Của ai ạ?"
    ba stern "Của ai thì người ta cũng không mặc nữa."
    if "kitchen" in visits:
        "Cass. Ba ngày vào, ba ngày ra, và một cái áo không ai lấy lại. Bỗng dưng cổ áo chật hẳn."
    menu:
        "Bà nhìn tôi, chờ tôi nói thật. Bà vẫn hay làm vậy hồi tôi còn nhỏ."
        "Kể cho bà nghe: các quy tắc, món nợ, những điều tôi thấy.":
            $ shift(devotion=-2)
            "Tôi kể. Không phải tất cả. Nhưng càng kể tôi càng nghe thấy nó, bằng giọng mình, và nó không còn hợp lý như lúc ở trong đầu."
            ba worry "Ông nội con cũng thế. Ông ấy tốt lắm, mỗi khi bà làm đúng ý."
            ren tired "Bà chưa kể con nghe bao giờ."
            ba worry "Bà tưởng không kể thì nó không di truyền."
        "“Con ổn mà bà. Cậu ấy tốt với con lắm.”":
            $ shift(devotion=1)
            ba stern "Ừ."
            "Bà không cãi. Bà vá lại chỗ khuy áo sắp đứt của tôi, và khâu chặt hơn mức cần thiết."
        "Hỏi bà về nhà Vane. Bà từng may cho họ." (need="Chứng cứ 3") if evidence >= 3:
            $ shift(evidence=2)
            $ elise_known = True
            ba gentle "Phu nhân Elise. Cái cô có túi kín đó. Bà nghe nói cô ấy bỏ chồng đi theo chuyến tàu ba giờ bốn mươi."
            ren normal "Người ta nói thế ạ?"
            ba stern "Người ta nói thế. Nhưng bà giữ vé gửi áo của cô ấy. Cô ấy hẹn sáng hôm sau ghé lấy. Ai lại đi trốn mà để quên áo khoác giữa mùa đông?"
            "Bà rút từ hộp kim chỉ một tấm vé giấy đã vàng. Bà giữ nó mười mấy năm, vì bà là người không vứt đồ của khách."
    ba gentle "Ren này. Con còn nhớ hồi nhỏ con nhặt con chó què về không? Con thức cả đêm canh nó."
    ren normal "Nó khỏi rồi bỏ đi mất."
    ba gentle "Ừ. Con khóc ba ngày. Rồi con bảo bà: nó đi được là con làm tốt rồi."
    "Tôi không nhớ mình từng nói câu đó. Tôi ước gì có ai nói lại cho Caelen nghe."
    nurse "Hết giờ thăm rồi ạ. Bên dinh thự có gọi, hỏi anh ra chưa."
    "Tôi ở với bà hai mươi sáu phút. Sổ ghi hai mươi lăm."
    return

## Kỳ đánh giá: Alden gọi về qua loa
label m2_review:
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene bg_vane_dining with slowfade
    show caelen uniform haughty at p_right
    show ren assistant normal at p_left
    with dissolve
    "Alden Vane không về ăn tối. Ông ta gọi về. Marcus đặt một chiếc loa bằng đồng ở ghế đầu bàn, trải khăn ăn trước nó, và rót rượu cho nó."
    "Tôi tưởng là đùa. Không ai cười."
    radio "Bắt đầu."
    caelen haughty "Doanh thu quý tăng bốn phần trăm, thưa cha. Điểm ở trường hạng nhất. Hai hợp đồng mới."
    radio "Ba hợp đồng. Con quên một cái, hay con giấu một cái?"
    "Tay Caelen nằm dưới bàn. Từ chỗ tôi đứng, tôi thấy ngón cái của cậu ta ấn vào lòng bàn tay, rất mạnh, đếm nhịp."
    caelen "Cái thứ ba chưa chắc chắn. Con không muốn báo cáo những gì chưa chắc chắn."
    radio "Lý do hay. Lý do là thứ người ta có khi không có kết quả. Đứng lên."
    "Cậu ta đứng lên. Trước mặt một cái loa."
    radio "Con đọc lại cho ta nghe, từ đầu. Lần này đừng thở ở giữa câu."
    "Cậu ta đọc lại. Rồi đọc lại. Đến lần thứ tư, xúp đã nguội, và giọng cậu ta không còn chỗ nào giống người."
    "Tôi nhận ra nhịp điệu này. Đứng. Chờ. Đọc lại. Tôi đã học nó ở thư phòng, từ một thầy giáo học nó ở đây."
    menu:
        "Marcus nhìn thẳng vào tường. Tôi đang cầm bình nước."
        "“Lỡ tay” làm vỡ bình nước.":
            $ shift(devotion=1, marcus_trust=1)
            play sound "audio/sfx_boom.wav" volume .4
            "Bình pha lê vỡ tan. Nước tràn tới chân loa. Có tiếng rè, rồi tiếng tắc."
            radio "Cái gì... thế? Marcus..."
            marcus stern "Đường dây chập, thưa ông chủ. Tôi sẽ cho sửa."
            "Marcus rút dây ra khỏi tường. Nó vốn chẳng ướt chút nào."
            caelen hurt "...Bình đó đáng giá mười một nghìn."
            ren awkward "Cộng vào nợ đi."
            "Cậu ta ngồi xuống, ăn hết đĩa xúp nguội, không nói gì. Tối đó tôi không bị gọi lần nào. Đó là cách cậu ta cảm ơn."
        "Đứng yên, ghi nhớ từng con số ông ta nhắc tới.":
            $ shift(evidence=2)
            "Hợp đồng thứ ba. Bến số chín. “Đối tác phương Bắc.” Alden nói ba lần chữ “hàng”, và không lần nào nói là hàng gì."
            "Tôi thuộc lòng như thuộc món trên thực đơn. Đến khuya, tôi ghi lại đủ, không thiếu con số nào."
            "Caelen không nhìn tôi khi đi ngang. Cậu ta biết tôi đã ở đó suốt, và không làm gì."
        "Quan sát Alden. Đó mới là người giỏi thật sự.":
            $ shift(corruption=2)
            "Ông ta không lớn tiếng lần nào. Ông ta chỉ để lại những khoảng trống, và con trai ông ta tự nhảy vào đó."
            "Caelen là bản sao, và còn run. Còn đây là bản gốc. Tôi thấy mình gật đầu theo nhịp."
    if devotion >= 8:
        "Khuya, tôi nghe tiếng bước chân đi qua đi lại trên trần. Tôi pha trà, mang lên, đặt trước cửa, gõ hai tiếng rồi xuống. Không ai bảo tôi làm thế."
        "Sáng ra tách trà đã cạn. Trên khay có mảnh giấy: “Hơi nguội.” Tôi giữ mảnh giấy đó."
    elif corruption >= 4:
        "Khuya, tôi đứng trước gương, thử nói một câu mà không thở ở giữa. Mất bảy lần."
    else:
        "Khuya, tôi nghe tiếng bước chân đi qua đi lại trên trần. Tôi nằm yên, và ghét mình vì thấy thương cậu ta, rồi ghét mình vì đã ghét điều đó."
    return

## Bến số chín: Niko
label m2_niko:
    scene bg_dock_fog with slowfade
    show ren assistant normal at p_left with dissolve
    "Trước khi người giao hàng tới, tôi thấy một dáng người tay dài đang lăn thùng dưới ánh đèn, bút chì gài sau tai."
    show niko happy at p_right with dissolve
    niko happy "Anh Ren! Trời ơi, anh mặc gì mà như chủ nhà băng vậy?"
    ren awkward "Sao em ở đây? Đây là bến số chín."
    niko lost "Lương gấp đôi. Cha em không tìm được việc từ hồi bị đuổi, nên em đi thay. Chỉ có điều phải đeo găng, với không được hỏi trong thùng có gì."
    "Cậu nhóc giơ tay lên khoe đôi găng. Đầu ngón tay cậu có những đốm sáng tím nhạt, như dính phấn."
    niko happy "Rửa hoài không ra. Đẹp ha? Ban đêm khỏi cần đèn."
    menu:
        "Những đốm sáng nhấp nháy theo nhịp tim cậu nhóc."
        "“Em nghỉ việc này đi. Anh nói thật.”":
            ren normal "Nghỉ đi, Niko. Ngay tuần này."
            niko happy "Còn sáu tuần nữa là em đủ tiền học rồi, anh Ren. Sáu tuần thôi."
            "Tôi không có sáu tuần lương để đưa cho cậu nhóc. Tôi có một cái đồng hồ vàng, và tôi đã không nghĩ tới nó cho đến khi xe chạy được nửa đường."
        "Đưa cậu nhóc đôi găng dày của tôi.":
            $ shift(marcus_trust=1)
            "Găng của Marcus phát, lót chì, tôi chưa hiểu vì sao người quản gia lại cần găng lót chì. Giờ thì tôi hiểu."
            niko happy "Ấm ghê. Em trả anh sau nha."
            hide niko with dissolve
            "Về nhà, Marcus nhìn tay trần của tôi. Ông không hỏi. Hôm sau có một đôi mới trên bàn, và một đôi nữa, cỡ nhỏ hơn."
        "Không nói gì. Tôi chỉ là người ký nhận.":
            $ shift(corruption=1)
            ren numb "Làm cẩn thận nhé."
            niko happy "Dạ, sếp!"
            "Cậu nhóc gọi tôi là sếp. Cậu nhóc không mỉa mai. Đó mới là chỗ tệ."
        "“Hôm nay em không được ở đây. Đi với anh, ngay.”" (secret=True) if ng and "car" in echoes:
            $ niko_safe = True
            "Tôi thấy nó trước khi nó xảy ra: cái thùng thứ bảy, tiếng nứt, và Tomas ngồi trong một căn hầm, bao trùm đầu. Tôi không biết vì sao mình thấy. Tôi chỉ biết là tôi đã từng đến trễ."
            ren fierce "Anh mua sáu tuần của em. Bằng cái này."
            "Tôi tháo mặt dây vàng thừa trên chiếc đồng hồ, dúi vào tay cậu nhóc, rồi đẩy cậu lên chuyến xe chở cá đầu tiên về hướng nam."
            niko lost "Anh Ren, anh làm em sợ đó..."
            ren tired "Anh biết. Vẽ cho anh con thuyền không chúi mũi."
            $ echo("niko")
            hide niko with dissolve
            "Hai mươi phút sau, cái thùng thứ bảy nứt ra. Không có ai đứng cạnh nó."
    return

## Lời mời của Vespera: mật mã trên vòng khóa
label m2_vespera:
    play music "audio/bgm_velvet.wav" fadeout 1.0 fadein 1.0
    scene bg_dock_fog with slowfade
    show vespera curious at p_right
    show ren assistant normal at p_left
    with dissolve
    "Một tuần sau, bà ta đợi tôi ở đúng chỗ đó. Không có thùng hàng. Chỉ có một cái hộp thiếc trên nắp cọc bến."
    vespera curious "Tôi tò mò về anh, chó hoang. Cậu chủ nhỏ thay trợ lý như thay găng. Anh trụ được tới mùa đông. Vì sao?"
    ren normal "Tôi nợ tiền."
    vespera bored "Ai cũng nợ tiền. Câu trả lời dở. Tôi cho anh cơ hội khác."
    vespera mock "Trong hộp có thứ anh sẽ muốn. Muốn mở thì phải trả lời: nhà Vane thật ra buôn bán cái gì? Hai chữ, sáu chữ cái. Đừng nghĩ như người làm thuê."
    menu:
        "Hộp thiếc có sáu vòng chữ."
        "Thử mở.":
            window hide
            $ ok = play_puzzle("puzzle_word", title="Chiếc hộp của Vespera",
                goal="“Họ không bán hàng, cũng không bán ma thuật. Họ bán thứ khiến người ta tự khóa mình lại, rồi nói cảm ơn.”\nHai chữ, viết liền, không dấu.",
                wheels=["TLANK", "NOHIU", "MTGSB", "AEOUI", "ANILY", "GNOTC"], answer="ANTOAN",
                hint="Caelen nói: “Chỉ có ở cạnh tôi, anh mới...” gì?")
            if ok:
                jump m2_vespera_open
            vespera bored "Tiếc thật. Người trả lời được câu đó thường không còn đeo đồng hồ của người khác."
            "Bà ta cất hộp vào áo choàng. Suốt đường về tôi nghĩ mãi về câu hỏi, và ghét việc tôi muốn biết đáp án tới vậy."
        "Để yên nó đó. Quà của người lạ thường có dây.":
            $ shift(devotion=1)
            ren normal "Tôi không nhận quà nữa."
            vespera curious "Ồ. Vậy là anh có học được gì đó. Hay anh chỉ đang trung thành? Từ xa nhìn vào thì giống nhau lắm."
    return

label m2_vespera_open:
    $ vespera_card = True
    play sound "audio/sfx_chain.wav"
    "An toàn. Nắp hộp bật ra với một tiếng thở nhẹ."
    vespera curious "Phải. Họ làm người ta sợ, rồi bán lại sự an toàn. Lời gấp mười lần vũ khí. Alden phát minh ra. Thằng bé thì còn làm giỏi hơn, vì nó tin vào món hàng của mình."
    "Trong hộp có hai thứ: một tấm danh thiếp đen in hình mặt trời khoét rỗng, và một phong bì."
    menu:
        "“Chỉ được cầm một,” bà ta nói."
        "Phong bì: danh sách các chuyến hàng qua bến số chín.":
            $ shift(evidence=2)
            vespera bored "Kẻ thích giấy tờ. Anh sẽ chết nghèo, nhưng chết đúng."
            "Bà ta vẫn nhét tấm danh thiếp vào túi áo tôi. “Phòng khi anh chán nghèo.”"
        "Danh thiếp: một chỗ đứng ở phía bên kia bàn.":
            $ shift(corruption=2)
            vespera curious "Kẻ thích ghế ngồi. Lúc nào chán làm đồ vật của người khác thì gọi tôi."
            "Tấm danh thiếp không có số điện thoại. Chỉ có một dòng: “Khi anh sẵn sàng, chúng tôi sẽ biết.”"
        "Không cầm gì. Hỏi vì sao bà ta tới đây." (need="Tha hóa dưới 6") if corruption < 6:
            $ shift(evidence=1, marcus_trust=1)
            ren normal "Bà không tới đây vì tôi. Bà tới vì đang lo. Bà sợ ai trong nhà Vane?"
            "Lần đầu tiên, bà ta quên chớp mắt."
            vespera bored "...Có một trang giấy bị thiếu. Trang đầu tiên. Nếu một ngày anh thấy nó, làm ơn đốt đi, vì lợi ích của tất cả."
            "Tôi về kể với Marcus. Ông làm rơi một cái thìa. Mười chín năm, tôi đoán đó là cái thìa đầu tiên."
    return

## Ổ khóa phù văn khi căn hầm sập cửa
label m2_runes:
    scene bg_basement_dark with dissolve
    play sound "audio/sfx_door.wav"
    "Cánh cửa hầm đóng sập sau lưng tôi. Trên mặt thép, chín phù văn lập lòe rồi tắt. Khóa dự phòng. Nó có nguồn điện riêng."
    "Tôi từng thấy Marcus mở nó: ông chạm một ô, những ô kề bên cũng đổi theo."
    window hide
    $ ok = play_puzzle("puzzle_runes", title="Khóa phù văn", goal="Chạm một ô sẽ đổi trạng thái của chính nó và các ô kề cạnh. Thắp sáng cả chín ô.",
        start=[False, False, False, True, True, True, False, True, False],
        hint="Chỉ cần bốn lần chạm: hai góc trên, ô chính giữa, và một ô ở hàng dưới cùng.")
    if ok:
        $ shift(evidence=1)
        "Ô cuối cùng sáng lên. Ổ khóa nhả ra êm ru. Tôi còn thừa đúng một phút để nhặt mẩu biên nhận rơi cạnh cửa."
    else:
        $ shift(devotion=1)
        "Tôi không mở được. Tôi đập cửa. Rồi cửa mở từ bên ngoài, và không có ai ở đó, chỉ có mùi nước hoa đắt tiền mà tôi pha trà cho mỗi sáng."
        "Cậu ta đã ở đó. Cậu ta đã nghe tôi đập cửa, và chờ một lúc rồi mới mở."
    return

## Cuối hồi hai: ba phiên bản
label m2_close:
    $ route = dominant()
    if route == "ink":
        jump m2_close_ink
    if route == "page":
        jump m2_close_page

    play music "audio/bgm_velvet.wav" fadeout 1.5 fadein 1.5
    scene bg_ren_quarters with slowfade
    show ren assistant tired at p_left
    show caelen uniform gentle at p_right
    with dissolve
    "Caelen đích thân mang khăn khô tới. Cậu ta không nhắc gì tới căn hầm. Cậu ta hỏi tôi có lạnh không."
    caelen gentle "Tôi đã bảo người ta lắp cái này cho anh."
    "Trên tường, cạnh giường, có một cái chuông nhỏ bằng đồng. Dây chuông chạy xuyên trần, lên phòng cậu ta."
    ren normal "Để tôi gọi cậu à?"
    caelen "Để tôi gọi anh."
    "Đêm đầu tiên nó reo lúc hai giờ. Cậu ta chỉ hỏi mấy giờ rồi. Đêm thứ hai, lúc ba giờ mười hai. Đêm thứ ba nó không reo, và tôi thức trắng để chờ."
    menu:
        "Đêm thứ tư. Ba giờ mười hai phút. Chuông im lặng."
        "Lên kiểm tra xem cậu ấy có sao không.":
            $ shift(devotion=2)
            "Tôi chạy lên trong hai phút. Cậu ta ngồi trên bậc cửa sổ hành lang, mặc nguyên đồng phục, nhìn xuống sân."
            caelen hurt "Tôi có gọi đâu."
            ren tired "Tôi biết."
            "Cậu ta gật đầu, như vừa ghi xong một dòng vào sổ. Từ đó chuông không cần reo nữa."
        "Nhét giẻ vào chuông, rồi ngủ.":
            $ shift(devotion=-2)
            "Tôi ngủ một mạch bảy tiếng. Tôi đã quên bảy tiếng dài thế nào. Trong mơ tôi vác xi măng, và rất vui."
            caelen haughty "Tối qua anh không nghe chuông à?"
            ren normal "Chuông hỏng. Để tôi sửa."
            "Tôi không sửa."
    return

label m2_close_ink:
    play music "audio/bgm_dread.wav" fadeout 1.5 fadein 1.5
    scene bg_vane_study with slowfade
    show ren assistant numb at p_left
    show caelen uniform haughty at p_right
    with dissolve
    "Tôi không run. Cả hai chúng tôi đều nhận ra điều đó cùng một lúc."
    ren numb "Hai chữ ký giả của tôi trong sổ. Nét chữ K sai. Người của cậu làm ẩu."
    caelen scheming "...Anh xuống hầm, thấy những thứ đó, rồi quay lên chê nét chữ?"
    ren numb "Nếu đã dùng tên tôi thì dùng cho đúng giá. Tôi muốn hai phần trăm của mỗi lô mang chữ ký tôi. Trừ vào nợ."
    "Im lặng. Cậu ta đang nhìn tôi như đêm đầu tiên trong hẻm, chỉ khác là lần này cậu ta đã đoán ra món đồ dùng để làm gì."
    caelen gentle "Một phần trăm."
    ren numb "Hai. Và tôi giữ bản sao của những tờ tôi ký."
    menu:
        "Cậu ta cười, nhưng nhích ghế ra sau một chút."
        "Dồn thêm: “Cậu cần tôi hơn tôi cần cậu.”":
            $ shift(corruption=2, devotion=-1)
            ren numb "Người trước tôi trụ được mấy tháng? Cậu cần tôi hơn tôi cần cậu, Caelen."
            caelen jealous "Cẩn thận đấy."
            ren numb "Tôi đang cẩn thận. Cậu dạy mà."
            "Tôi được hai phần trăm. Tôi đứng ở hành lang mười phút, chờ thấy tởm. Nó không tới."
        "Dừng ở đó. Tôi vừa nghe thấy giọng mình.":
            $ shift(corruption=-1, evidence=1)
            "Tôi vừa mặc cả trên lưng những người dưới hầm. Hai phần trăm của một người là bao nhiêu? Một bàn tay?"
            ren tired "Quên phần trăm đi. Tôi chỉ giữ bản sao thôi."
            "Đó là thứ duy nhất tôi mang ra khỏi phòng. Lát sau tôi mới thấy tay mình bắt đầu run. Tôi mừng vì nó còn biết run."
    return

label m2_close_page:
    play music "audio/bgm_theme.wav" fadeout 1.5 fadein 1.5
    scene bg_ren_quarters with slowfade
    show ren assistant tired at p_mid with dissolve
    "Tôi thay áo ướt, khóa cửa, rồi viết. Tên người bị thẩm vấn: không biết. Giờ: ba giờ kém. Hai cột, chín mươi nghìn. Black Sun. Mười hai ống."
    "Tôi viết tới khi tay cứng lại. Viết ra thì nó nằm trên giấy. Không viết ra, sáng mai Caelen sẽ giải thích cho tôi nghe rằng tôi đã mơ."
    play sound "audio/sfx_door.wav"
    "Có tiếng chân ngoài cửa. Dừng lại. Khe sáng dưới cửa bị che mất một nửa."
    menu:
        "Tờ giấy còn ướt mực trên tay tôi."
        "Nuốt nó.":
            $ shift(evidence=-1, marcus_trust=1)
            "Mực có vị sắt. Cửa mở. Là Marcus. Ông nhìn cái miệng đang nhai của tôi, rồi đặt một cốc nước xuống bàn."
            marcus stern "Lần sau dùng bút chì. Dễ nuốt hơn."
        "Nhét vào lớp lót áo, chỗ bà vá.":
            $ shift(evidence=1)
            "Tay tôi tìm thấy một cái túi kín mà tôi không biết là có. Bà đã khâu nó hôm tôi tới thăm. Bà không nói gì cả."
            "Bước chân đi tiếp. Tôi ngồi ôm cái áo khoác tới sáng."
        "Đẩy nó qua khe cửa, đánh cược rằng đó là Marcus." (need="Niềm tin của Marcus 2") if marcus_trust >= 2:
            $ shift(marcus_trust=2, evidence=1)
            "Tờ giấy trượt ra ngoài. Im lặng rất lâu. Rồi nó trượt trở vào."
            "Có thêm một dòng, nét chữ thẳng như thước kẻ: “Tên anh ta là Aldous Reeve. Có vợ. Viết cho đúng.”"
    return
