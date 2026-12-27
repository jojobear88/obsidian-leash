## HỒI 2 — Leo thang & Vết nứt của chiếc lồng ################################

label act2:
    call chapter("HỒI HAI", "Lưới nhung", "“Chỉ có ở cạnh tôi, anh mới an toàn.\nAnh muốn bỏ mặc tôi sao?”") from _call_chapter_1

    ## 2.1 Quà tặng có điều kiện
    play music "audio/bgm_velvet.wav" fadein 2.0
    scene bg_ren_quarters with slowfade
    "Mùa đông. Tôi có phòng riêng, chăn ấm, và một cửa sổ có song. “Để chống trộm,” Marcus nói."
    show caelen uniform gentle at p_right
    show ren assistant normal at p_left
    with dissolve
    caelen gentle "Tôi đã chuyển bà anh sang viện dưỡng lão trên đồi. Có vườn. Có y tá riêng."
    ren normal "Cậu... Cảm ơn cậu. Nhưng sao không hỏi tôi trước?"
    caelen hurt "Tôi tưởng anh sẽ vui."
    "Tôi thấy mình đang xin lỗi. Tôi không nhớ đã làm gì sai."
    caelen gentle "Còn một chuyện nhỏ. Quán ăn đó, những người ở cảng. Kẻ tấn công tôi đêm ấy vẫn chưa bị bắt. Anh cứ tới lui như vậy, chúng sẽ lần theo anh. Rồi tới ông Hob."
    caelen "Tôi không cấm anh. Tôi chỉ lo thôi."

    scene cg_severed_ties at cg_drift with slowfade
    "Cậu ta đặt trước mặt tôi một chiếc điện thoại mới. Chiếc cũ của tôi nằm bên cạnh, màn hình đã vỡ từ lúc nào."
    menu:
        "Danh bạ mới chỉ có một số."
        "Cậu ta nói đúng. Tôi sẽ cắt liên lạc, để bảo vệ họ.":
            $ shift(devotion=2)
            "Tôi gửi cho ông Hob một tin nhắn: “Cháu bận, đừng chờ.” Ông trả lời bằng một chữ “Ừ”. Tôi nhìn chữ đó rất lâu."
        "Đồng ý ngoài miệng. Nhưng thuộc lòng số của ông Hob.":
            $ shift(devotion=-1, evidence=1)
            $ knows_number = True
            "Bảy chữ số. Tôi lặp lại trong đầu mỗi tối, như người ta đọc kinh."
            "Mỗi thứ Tư, tôi gọi từ buồng điện thoại sau nhà giặt. Tôi bắt đầu kể cho ông Hob nghe những gì mình thấy. Ông ghi lại tất cả sau những tờ hóa đơn."

    call m2_grandma
    call x_cass

    ## 2.2 Kỷ luật
    play music "audio/bgm_velvet.wav" fadeout 1.0 fadein 1.0
    scene bg_vane_study with slowfade
    "Rồi tới các quy tắc. Chúng đến từng cái một, cái nào cũng có lý."
    letter "Một. Khi tôi gọi, anh có mặt trong ba phút."
    letter "Hai. Anh không nói “tôi nghĩ”. Anh nói “thưa cậu”."
    letter "Ba. Anh không ra khỏi cổng nếu tôi không biết."
    show ren assistant tired at p_left
    show caelen uniform haughty at p_right
    with dissolve
    caelen haughty "Bốn phút hai mươi giây."
    ren tired "Tôi ở dưới kho. Marcus nhờ tôi..."
    caelen jealous "Tôi không hỏi anh ở đâu. Đứng đó. Khi nào tôi đọc xong cuốn này, chúng ta nói chuyện."
    hide caelen with dissolve
    play sound "audio/sfx_heart.wav"
    "Cuốn sách dày năm trăm trang. Kim đồng hồ đi hết một vòng. Rồi hai vòng. Cậu ta không nhìn tôi lấy một lần."
    "Điều tệ nhất không phải là đôi chân. Mà là tôi bắt đầu mong cậu ta ngẩng lên."

    menu:
        "Hai giờ sáng."
        "Đứng yên. Nếu tôi chịu được, cậu ta sẽ hài lòng.":
            $ shift(devotion=2)
            show caelen uniform gentle at p_right with dissolve
            caelen gentle "Giỏi lắm. Ngồi đi, tôi pha trà cho anh rồi."
            "Tách trà còn nóng. Tôi suýt khóc vì một tách trà. Khi đó tôi mới biết mình đã đi xa tới đâu."
        "Kéo ghế ngồi xuống.":
            $ shift(devotion=-1)
            show caelen uniform jealous at p_right with dissolve
            ren fierce "Tôi nợ cậu tiền. Không nợ cậu cái chân."
            "Im lặng. Rồi cậu ta gập sách lại, cẩn thận kẹp dải lụa đánh dấu trang."
            caelen hurt "Anh nghĩ tôi làm vậy cho vui à? Lần trước có người đến trễ bốn phút, tôi mất bốn mươi mũi khâu trong con hẻm đó."
            "Tôi nhớ rõ mình chỉ băng một vết cắt. Nhưng cậu ta nói chắc chắn tới mức tôi bắt đầu nghi ngờ trí nhớ của mình."
        "Học theo: im lặng, và quan sát cậu ta.":
            $ shift(corruption=1)
            "Tôi thôi nhìn đồng hồ, chuyển sang nhìn cậu ta. Cậu ta lật trang mỗi hai phút, đều đặn, kể cả những trang chỉ có hình. Cậu ta không hề đọc."
            "Thì ra sự im lặng là một công cụ. Tôi ghi nhớ cách dùng nó."

    call m2_review
    call x_storm
    call m2_niko

    ## 2.3 Đòn bẩy vùng xám
    play music "audio/bgm_velvet.wav" if_changed
    scene bg_dock_fog with slowfade
    play ambient "audio/amb_rain.wav" volume .25
    "Tháng Hai, tôi được giao ký nhận hàng ở bến số chín. Thùng niêm phong bằng sáp đen, in hình mặt trời bị khoét rỗng."
    show vespera bored at p_right
    show ren assistant normal at p_left
    with dissolve
    vespera bored "Người mới. Mùi xà phòng rẻ tiền dưới lớp nước hoa đắt tiền. Dễ thương thật."
    ren normal "Tôi cần kiểm hàng trước khi ký."
    vespera curious "Ồ? Lần cuối có người đòi kiểm hàng, tôi đã tặng anh ta một mẫu thử. Anh ta sáng rực suốt ba ngày."
    vespera mock "Vespera Nyx. Cứ hỏi cậu chủ nhỏ của anh xem tôi bán gì. Tôi rất muốn thấy mặt anh lúc đó."
    hide vespera with dissolve
    stop ambient fadeout 1.0
    scene bg_vane_study with dissolve
    show caelen uniform gentle at p_right
    show ren assistant normal at p_left
    with dissolve
    menu:
        "Tờ biên nhận đợi chữ ký của tôi."
        "Ký. Không hỏi gì cả.":
            $ shift(corruption=1, devotion=1)
            play sound "audio/sfx_page.wav"
            caelen gentle "Anh thấy không? Chúng ta phối hợp tốt đến thế nào."
            "Tên tôi nằm trên giấy. Không phải tên cậu ta. Mãi về sau tôi mới để ý."
        "Hỏi thẳng: trong thùng có gì?":
            ren normal "Trong thùng có gì? Tôi là người ký, tôi cần biết."
            caelen hurt "Anh nghi ngờ tôi đến mức đó sao?"
            caelen "Tôi đã trả tiền cho trái tim của bà anh. Tôi chưa từng hỏi anh định trả bằng gì. Vậy mà anh hỏi tôi trong thùng có gì."
            ren tired "Tôi không có ý..."
            caelen gentle "Tôi biết anh không có ý đó. Ký đi, rồi mình quên chuyện này."
            $ shift(devotion=1)
            "Tôi ký. Và tôi là người nói xin lỗi."
        "Ký, nhưng giữ lại một bản giấy than.":
            $ shift(evidence=1)
            play sound "audio/sfx_page.wav"
            "Tôi ấn bút mạnh hơn bình thường. Tờ giấy than bên dưới gập làm tư, nằm trong đế giày."

    call m2_vespera

    ## 2.4 Căn hầm và sổ sách mực đen
    play music "audio/bgm_dread.wav" fadeout 1.0 fadein 1.0
    scene bg_vane_foyer with slowfade
    "Đêm đó mất điện. Hàng rào ma-kỹ thuật tắt trong mười một phút. Cánh cửa dưới cầu thang, cánh cửa chưa bao giờ mở, hé ra một khe."
    "Có tiếng người dưới đó. Tiếng ai đó cố không kêu lên."
    play sound "audio/sfx_door.wav"
    scene bg_basement_dark with slowfade
    show marcus alert at p_right
    show mob crowd at p_left
    with dissolve
    marcus stern "Tên của người đã mở cổng số hai. Tôi hỏi lần cuối."
    "Tay Marcus bốc lên một thứ ánh sáng tím. Ma pháp, ở ngoài dungeon. Thứ mà luật của cả thế giới này nói là không thể."
    play sound "audio/sfx_boom.wav" volume .6
    show mob at jolt
    "Tôi bịt miệng mình lại. Người đàn ông gục xuống. Marcus nhìn tay mình một lúc, như thể nó là của người khác, rồi kéo người đó vào phòng trong."
    hide marcus
    hide mob
    with dissolve
    scene cg_ledger_discovery at cg_drift with slowfade
    $ saw_ledger = True
    "Trên bàn, cuốn sổ mở sẵn. Hai cột, chữ rất đẹp."
    letter "Tập đoàn Vane & Aurelia. Phí logistics: 90.000.\nHội Mực Đen. Thanh lý nhân chứng: 90.000."
    letter "Đối tác: Black Sun. Mười hai ống dị vật kích hoạt. Người ký nhận: Renzo Kade."
    "Tên tôi. Bảy lần. Có hai chữ ký tôi chưa từng ký."

    menu:
        "Mười một phút sắp hết."
        "Xé một trang, giấu vào áo.":
            $ shift(evidence=2)
            play sound "audio/sfx_page.wav"
            "Tiếng giấy rách to như tiếng súng. Tôi chạy về phía cửa."
        "Chạy. Ngay lập tức.":
            "Tôi không nghĩ được gì ngoài cái cổng."
        "Đọc tiếp. Tìm xem cuốn sổ này vận hành ra sao.":
            $ shift(corruption=1, evidence=1)
            "Tôi đọc. Và phần đáng sợ là tôi hiểu. Mọi tội ác trong này đều cân đối. Ai làm ra nó hẳn rất tự hào."

    call m2_runes
    play ambient "audio/amb_rain.wav" fadein 1.0
    scene bg_vane_courtyard_raid
    show expression Solid("#0a1024b0") as nighttint
    with slowfade
    "Cổng chính ở ngay kia. Mưa trắng trời."
    show caelen uniform gentle at p_mid with dissolve
    caelen gentle "Ba giờ mười hai phút. Anh định đi đâu mà không mang ô?"
    ren panic "Tôi thấy hết rồi. Căn hầm. Cuốn sổ. Tên tôi."
    caelen haughty "Vậy anh cũng thấy là tên tôi không có trong đó."
    caelen gentle "Bước qua cổng, anh là người ký nhận hàng của Black Sun. Bà anh là thân nhân của người ký nhận hàng của Black Sun. Viện dưỡng lão trên đồi rất kén khách, Ren ạ."
    ren fierce "Cậu đe dọa tôi?"
    caelen hurt "Tôi đang bảo vệ anh! Anh tưởng ai giữ tên anh khỏi tay cha tôi suốt mấy tháng nay?"
    caelen "Chỉ có ở cạnh tôi, anh mới an toàn. Anh muốn bỏ mặc tôi sao?"
    "Cậu ta run lên. Vì lạnh, vì sợ, hay vì biết run đúng lúc. Tôi không còn phân biệt được nữa."
    if devotion >= 8:
        "Và điều đáng sợ nhất: tôi không muốn phân biệt."
    else:
        "Tôi nhìn cánh cổng. Rồi nghĩ đến bà."
    play sound "audio/sfx_door.wav"
    "Tôi quay vào. Phía sau, hàng rào sáng trở lại."
    stop ambient fadeout 2.0
    hide nighttint
    call m2_close
    return
