import json
import os
from django.conf import settings

from django.http import JsonResponse
from django.shortcuts import render, HttpResponse, redirect
from django.views.decorators.csrf import ensure_csrf_cookie


# Create your views here.
wii_SN_Path = os.path.join(settings.BASE_DIR,'WiiSNapp','static','wii_SN.json')
serv_wii_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'serv_wii.json')
info_display_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'info_display.json')
service_display_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'service_display.json')

Atari_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'Atari_games_edit.txt')
GB_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'GB_games_ed.txt')
GBA_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'GBA_games_ed.txt')
GBC_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'GBC_games_ed.txt')
GC_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'GC_games.txt')
SNES_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'SNES_games_ed.txt')
wii_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'wii_games.txt')
WiiWare_games_Path = os.path.join(settings.BASE_DIR, 'WiiSNapp', 'static', 'WiiWare.txt')

def home(request):
    # return HttpResponse("Wii!")

    with open(wii_SN_Path) as m:
        measure = json.load(m)

        for k, v in measure.items():
            if v == "None":
                del measure[k]
                break

        length = len(measure)


    with open(serv_wii_Path) as serv:
        service = json.load(serv)

        for k, v in service.items():
            if v == "None":
                del service[k]
                break

        s_len = len(service)

    totality = length + s_len

    return render(request, "base.html", {'modded': length, 'total': totality, 'serviced': s_len})


def add(request):
    with open(wii_SN_Path) as file:
        # jresult = file.read()
        jsonstring = json.load(file)

        for k, v in jsonstring.items():
            if v == "None":
                del jsonstring[k]
                break

    with open(serv_wii_Path) as serv:
        servpull = json.load(serv)

        for k, v in servpull.items():
            if v == "None":
                del servpull[k]
                break

    return render(request, "managepage1.html", {'jsonstring': jsonstring, 'servpull': servpull})


def information(request):
    with open(info_display_Path) as info:
        infodisplay = json.load(info)

        for i, j in infodisplay.items():
            if i == "Wii #None":
                del infodisplay[i]
                break

    with open(service_display_Path) as info:
        servinfodisplay = json.load(info)

        for i, j in servinfodisplay.items():
            if i == "Serviced_Wii #None":
                del servinfodisplay[i]
                break

    return render(request, "information.html", {'infodisplay': infodisplay, 'servinfodisplay': servinfodisplay})


def info_plus(request):
    with open(info_display_Path) as infodict:
        infocat = json.load(infodict)

    with open(info_display_Path, "w") as plusinfocat:

        wiikey = request.GET.get('wiikey')

        namekey = request.GET.get('namekey')
        price_val = request.GET.get('price_val')

        infocat.update({f"Wii #{wiikey}": {f"{namekey}": f"${price_val}"}})

        json.dump(infocat, plusinfocat, indent=4)

    with open(service_display_Path) as servplus:
        servinfoadd = json.load(servplus)

    with open(service_display_Path, "w") as servwriteinfo:
        servkey = request.GET.get('servkey')
        servname = request.GET.get('servname')
        servprice = request.GET.get('servprice')

        servinfoadd.update({f"Serviced_Wii #{servkey}": {f"{servname}": f"${servprice}"}})

        json.dump(servinfoadd, servwriteinfo, indent=4)

    return render(request, "infoplus.html")


def info_delete(request):
    with open(info_display_Path) as infodict:
        infocat = json.load(infodict)

    with open(info_display_Path, "w") as plusinfocat:

        wiikey = request.GET.get('delwiikey')

        for k in infocat:
            if k == f"Wii #{wiikey}":
                del infocat[k]
                break

        json.dump(infocat, plusinfocat, indent=4)

    with open(service_display_Path) as servplus:
        servinfoadd = json.load(servplus)

    with open(service_display_Path, "w") as servwriteinfo:
        servkey = request.GET.get('delservkey')

        for k in servinfoadd:
            if k == f"Serviced_Wii #{servkey}":
                del servinfoadd[k]
                break

        json.dump(servinfoadd, servwriteinfo, indent=4)

    return render(request, "infodel.html")


def pluswii(request):
    with open(wii_SN_Path, 'r') as f:
        exist = json.load(f)

        for k, v in exist.items():
            if v == "None":
                del exist[k]
                break

    with open(wii_SN_Path, 'w') as uf:
        key = request.GET.get('key')
        value = request.GET.get('value')

        exist.update({f"Wii #{key}": f"{value}"})

        json.dump(exist, uf, indent=4)

    with open(serv_wii_Path, 'r') as f:
        serv_exist = json.load(f)

        for k, v in serv_exist.items():
            if v == "None":
                del serv_exist[k]
                break

    with open(serv_wii_Path, 'w') as sf:
        s_key = request.GET.get('serv')
        s_value = request.GET.get('num_0x')

        serv_exist.update({f"Serviced_Wii #{s_key}": f"{s_value}"})

        json.dump(serv_exist, sf, indent=4)

    return render(request, "plus-wii.html")


def delwii(request):
    with open(wii_SN_Path, 'r') as f:
        del_exist = json.load(f)

        for k, v in del_exist.items():
            if v == "None":
                del del_exist[k]
                break

    with open(wii_SN_Path, 'w') as del_f:

        delvalue = request.GET.get('delvalue')

        for k, v in del_exist.items():
            if v == delvalue:
                del del_exist[k]
                break

        json.dump(del_exist, del_f, indent=4)

    # new vvv

    with open(serv_wii_Path, 'r') as f:
        serv_del = json.load(f)

        for k, v in serv_del.items():
            if v == "None":
                del serv_del[k]
                break

    with open(serv_wii_Path, 'w') as servdel_f:

        servdelvalue = request.GET.get('s_delete_')

        for k, v in serv_del.items():
            if v == servdelvalue:
                del serv_del[k]
                break

        json.dump(serv_del, servdel_f, indent=4)

    return render(request, "del-wii.html")


def cvp_cal(request):
    global profit
    global rounded

    int_cost = request.GET.get('cost')
    res_pri = request.GET.get('S_Px')

    if int_cost is None and res_pri is None:
        pass
    else:
        profit = float(res_pri) - float(int_cost)
        rounded = round(profit, 4)
        return render(request, "cvp.html", {'profit': rounded})

    return render(request, "cvp.html")


def filemanageindex(request):
    with open(Atari_games_Path) as atari:
        read_atari = len(atari.readlines())

    with open(GB_games_Path) as gameboy:
        read_gameboy = len(gameboy.readlines())

    with open(GBA_games_Path) as gameboyA:
        read_gameboyA = len(gameboyA.readlines())

    with open(GBC_games_Path) as gameboyC:
        read_gameboyC = len(gameboyC.readlines())

    with open(SNES_games_Path) as snes:
        read_snes = len(snes.readlines())

    with open(GC_games_Path) as gamecube:
        read_gamecube = len(gamecube.readlines())

    with open(wii_games_Path) as wiigames:
        read_wiigames = len(wiigames.readlines())

    with open(WiiWare_games_Path) as wiiware:
        read_wiiware = len(wiiware.readlines())

    totalgamecount = read_wiigames + read_gamecube + read_snes + read_gameboyC + read_gameboyA + read_gameboy + read_atari + read_wiiware

    return render(request, "FM1.html", {
        'readatari': read_atari,
        'read_gameboy': read_gameboy,
        'read_gameboyA': read_gameboyA,
        'read_gameboyC': read_gameboyC,
        'read_snes': read_snes,
        'read_gamecube': read_gamecube,
        'read_wiigames': read_wiigames,
        'totalgamecount': totalgamecount,
        'read_wiiware': read_wiiware
    })


def displaywiigames(request):
    with open(wii_games_Path, "r") as wiilist:
        wii_read = wiilist.readlines()
        # print(type(wii_read))

    return render(request, "displaywii.html", {'wii_read': sorted(wii_read)})


def displaygamecubegames(request):
    with open(GC_games_Path, "r") as gclist:
        gc_read = gclist.readlines()

    return render(request, "displaygamecube.html", {'gc_read': sorted(gc_read)})


def displaygameboyO(request):
    with open(GB_games_Path, "r") as gblist:
        gb_read = gblist.readlines()

    return render(request, "displaygameboyO.html", {'gb_read': sorted(gb_read)})


def displaygameboyA(request):
    with open(GBA_games_Path, "r") as gbalist:
        gba_read = gbalist.readlines()

    return render(request, "displaygameboyA.html", {'gba_read': sorted(gba_read)})


def displaygameboyC(request):
    with open(GBC_games_Path, "r") as gbclist:
        gbc_read = gbclist.readlines()

    return render(request, "displaygameboyC.html", {'gbc_read': sorted(gbc_read)})


def displaysnes(request):
    with open(SNES_games_Path, "r") as sneslist:
        snes_read = sneslist.readlines()

    return render(request, "displaysnes.html", {'snes_read': sorted(snes_read)})


def displayatari(request):
    with open(Atari_games_Path, "r") as atarilist:
        atari_read = atarilist.readlines()

    return render(request, "displayatari.html", {'atari_read': sorted(atari_read)})
