## Dây Xích Mực Đen (Obsidian Leash) #########################################
##   act1.rpy .. act4.rpy : bốn hồi      endings.rpy : các kết thúc

label splashscreen:
    scene black
    if not persistent.warned:
        call screen content_warning
        $ persistent.warned = True
    return

label start:
    $ quick_menu = True
    ## Đã xem ít nhất một kết thúc: mở các "dư âm" và kết ẩn dành cho lần chơi lại.
    $ ng = len(persistent.endings) > 0
    call act1 from _call_act1
    call act2 from _call_act2
    call act3 from _call_act3
    call act4 from _call_act4
    return
