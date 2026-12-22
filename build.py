# Собирает index.html страницы «Эпилания для салонов-партнёров: что сделано 22.12» из списка ниже. Кадры в img/.
import html, pathlib
H = pathlib.Path(__file__).parent
A = '<a href="https://partners.epilaniya.ru/partners/">partners.epilaniya.ru</a>'
S = [
 ("vhod", "Общий вход для салонов-партнёров",
  "Запустил общий вход для салонов-партнёров " + A + " на отдельном сервере. Партнёр вводит логин и попадает в CRM своего салона.",
  [("Открыть " + A + ", вписать почту, с которой салон входит в CRM, нажать «Далее».", "1-vhod"),
   ("Вход сам находит салон и открывает его страницу пароля. Вписать пароль, нажать «Войти».", "1-parol"),
   ("Открывается журнал своего салона. Данных других салонов и Эпилании в нём нет.", "1-zhurnal")]),
 ("registraciya", "Регистрация салона самим партнёром",
  "Партнёр может сам зарегистрировать салон на сайте: название, город, адрес, свой логин и пароль. CRM создаётся сама.",
  [("На " + A + " нажать «Нет CRM? Зарегистрировать салон».", "2-ssylka"),
   ("Заполнить название, город, адрес, имя, почту для входа и пароль, нажать «Создать CRM». Через пару минут откроется готовая CRM салона: филиал, кассы и настройки уже стоят.", "2-registraciya")]),
 ("parol", "«Забыли пароль?»",
  "Сделал «Забыли пароль?»: письмо со ссылкой приходит на почту. Настроил отправку почты с partners.epilaniya.ru.",
  [("На странице пароля нажать «Забыли пароль?».", "3-zabyli-ssylka"),
   ("Проверить почту и нажать «Прислать ссылку». На почту придёт письмо со ссылкой, по ней задаётся новый пароль. Письмо может попасть в «Спам».", "3-zabyli-forma")]),
 ("kopii", "Ночные резервные копии",
  "Настроил ночные резервные копии всех салонов, хранятся 14 дней. Восстановить салон можно одной командой.",
  [("Нажимать ничего не нужно. Каждую ночь в 03:30 по Москве сервер сам сохраняет копию каждого салона: базу, ключи подключений и файлы. Копии хранятся 14 дней. Если салону нужно вернуть вчерашнее состояние, я восстанавливаю его одной командой на сервере.", None)]),
 ("yazyk", "Язык CRM: русский или азербайджанский",
  "Сделал смену языка в настройках салона (русский или азербайджанский): вместе с интерфейсом переводятся и данные шаблона.",
  [("«Настройки» → «Сеть» → «Язык и валюта». Нажать на поле «Язык CRM».", "5-yazyk"),
   ("Выбрать «Azərbaycan dili».", "5-spisok"),
   ("Нажать «Сохранить».", "5-sohranit"),
   ("Вся CRM переходит на азербайджанский: меню, кнопки, статусы и данные шаблона. Обратно на русский меняется там же.", "5-az-zhurnal")]),
 ("kanaly", "Каналы: ВКонтакте, Авито, ЮKassa",
  "Подключил каналы у партнёров. ВКонтакте, Авито и ЮKassa салон подключает сам в настройках, входящие приходят в «Переписку». Запустил у салонов фоновую службу: она разбирает входящие, отправляет ответы, проверяет оплаты и выполняет правила воронки.",
  [("«Настройки» → «Сообщения» → «Подключения». Нажать «Добавить канал».", "6-podklyucheniya"),
   ("Выбрать ВКонтакте или Авито. Telegram пока серый: с сервера в Москве Telegram закрыт, нужен посредник за границей.", "6-dobavit"),
   ("Вписать ключ группы ВКонтакте (у Авито: Client ID и Client secret из кабинета Авито) и нажать «Подключить».", "6-vk-klyuch"),
   ("Канал появляется в списке с состоянием «Работает».", "6-vk-rabotaet"),
   ("Сообщение, которое клиент пишет в группу, само приходит в «Переписку». Ответ отсюда уходит клиенту.", "6-perepiska"),
   ("ЮKassa: «Настройки» → «Финансы» → «ЮKassa», нажать «Подключить ЮKassa» и вписать номер магазина и секретный ключ. Оплата по ссылке отмечается в CRM сама.", "6-yookassa")]),
 ("vyhod", "Вход в разные салоны с одного браузера",
  "Исправил зацикливание входа, когда с одного браузера заходят в разные салоны.",
  [("Нажать «Выйти из аккаунта» внизу слева.", "7-vyhod"),
   ("На странице пароля нажать «Другой салон».", "7-drugoy"),
   ("Вписать почту другого салона и нажать «Далее».", "7-snova-vhod"),
   ("После пароля сразу открывается журнал нужного салона, без бесконечной переадресации.", "7-snova-zhurnal")]),
]
nav = "".join(f'<a href="#{k}">{i}. {html.escape(t)}</a>' for i, (k, t, _, _) in enumerate(S, 1))
body = []
for i, (k, t, lead, steps) in enumerate(S, 1):
  li = []
  for n, (text, img) in enumerate(steps, 1):
    pic = f'<figure><img src="img/{img}.jpg" alt="{html.escape(text.split(".")[0])}" loading="lazy" width="1440" height="860"></figure>' if img else ""
    num = f'<b class="n">{n}</b>' if len(steps) > 1 else ""
    li.append(f'<li>{num}<p>{text}</p>{pic}</li>')
  body.append(f'<section id="{k}"><h2><span>{i}</span>{html.escape(t)}</h2><p class="lead">{lead}</p><ol>{"".join(li)}</ol></section>')
page = f'''<!DOCTYPE html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Эпилания для салонов-партнёров: что сделано 22.12</title>
<meta name="claude:search" content="Пошаговая памятка по CRM для салонов-партнёров: общий вход, регистрация салона, восстановление пароля, ночные копии, смена языка, подключение каналов и вход в разные салоны. Под каждым шагом кадр экрана с отмеченной кнопкой. Светлая страница в розово-голубых тонах.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light;--bg:#f5f8fc;--ink:#1d2733;--mute:#5b6876;--card:#fff;--line:#dfe6ee;--acc:#c2365f;--soft:#fdeef3}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 "Golos Text",system-ui,sans-serif;overflow-x:clip}}
a{{color:var(--acc)}}html{{scroll-padding-top:72px;scroll-behavior:smooth}}
header{{background:linear-gradient(135deg,#fff 0%,var(--soft) 100%);border-bottom:1px solid var(--line)}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 20px}}
header .wrap{{padding-top:40px;padding-bottom:28px}}
.logo{{display:flex;align-items:center;gap:10px;font-weight:700;font-size:20px}}
.logo i{{width:36px;height:36px;border-radius:12px;background:var(--soft);display:grid;place-items:center;font-style:normal;color:var(--acc)}}
h1{{font-size:clamp(30px,5vw,46px);line-height:1.08;margin:18px 0 10px;letter-spacing:-.01em}}
header p{{margin:0;color:var(--mute);max-width:62ch}}
nav{{position:sticky;top:0;z-index:2;background:rgba(245,248,252,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}}
nav .wrap{{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px}}
nav a{{flex:none;text-decoration:none;color:var(--ink);font-size:14px;padding:7px 12px;border-radius:999px;background:#fff;border:1px solid var(--line)}}
nav a:hover{{border-color:var(--acc);color:var(--acc)}}
@media(max-width:900px){{nav{{position:static}}}}
section{{padding:44px 0 8px}}
h2{{display:flex;align-items:center;gap:14px;font-size:clamp(24px,3.4vw,32px);line-height:1.15;margin:0 0 10px}}
h2 span{{flex:none;width:44px;height:44px;border-radius:14px;background:var(--acc);color:#fff;display:grid;place-items:center;font-size:20px}}
.lead{{margin:0 0 22px;color:var(--mute);max-width:70ch}}
ol{{list-style:none;margin:0;padding:0;display:grid;gap:26px}}
li{{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:18px 18px 18px}}
li p{{margin:0;font-weight:500;max-width:70ch}}
li .n{{float:left;margin:0 12px 4px 0;width:30px;height:30px;border-radius:50%;background:var(--soft);color:var(--acc);display:grid;place-items:center;font-size:15px}}
figure{{margin:14px 0 0;clear:both}}
figure img{{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line)}}
footer{{padding:40px 0 56px;color:var(--mute);font-size:14px}}
</style></head><body>
<header><div class="wrap"><div class="logo"><i>✿</i>эпилания · для салонов-партнёров</div>
<h1>Что сделано 22.12: куда идти и что нажимать</h1>
<p>Семь пунктов, по каждому шаги с кадрами экрана. Красной рамкой отмечено, что нажимать. Кадры сняты на пробном салоне «Нур» с вымышленными данными, адрес для партнёров {A}.</p></div></header>
<nav><div class="wrap">{nav}</div></nav>
<main class="wrap">{"".join(body)}</main>
<footer class="wrap">Эпилания, 22.12.2026</footer>
</body></html>'''
(H / "index.html").write_text(page, encoding="utf-8")
print("ok", len(page))
