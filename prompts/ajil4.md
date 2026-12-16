# Ажил 4: Synthetic өгөгдөл

- AI: Claude Sonnet 5 (claude.ai, нэг chat)
- Огноо: 2026-12-16 / 2026-12-17
- check_data.py, users-bad.csv: өөрөө бичсэн (AI ашиглаагүй)

## Prompt 1

~~~text
20 мөр зохиомол хэрэглэгчийн өгөгдөл CSV хэлбэрээр үүсгэ. Багана: name,email,age,country,role. Эхний мөр нь толгой (header). PII агуулаагүй, бодит мэт боловч бүрэн зохиомол байх ёстой. Зөвхөн CSV-г кодын блокоор өг.
~~~

Хариу: нэрс нь бодит мэт биш байсан (жишээ нь "Anar Testbold", "Amara Placeholder").

## Prompt 2

~~~text
nernuud ni yagad iim hudlaa baina, unen bolgii
~~~

Хариу: бодит мэт нэртэй 20 мөр. Энэ нь эхний `users.csv` (commit `3c5b51f`), шалгалт `results/check-v1.txt`: 0 асуудал.

## Prompt 3 (сайжруулсан)

~~~text
Дахин 20 мөр үүсгэ, гэхдээ илүү тодорхой шаардлагатай: багана name,email,age,country,role. Email бүр давтагдашгүй, зөвхөн example.com/example.org/example.net домэйн. Age нь 18-65 хоорондын бүхэл тоо. Role нь зөвхөн developer, tester, admin, designer, manager, analyst, viewer-ийн нэг. Бүх талбар заавал бөглөгдсөн. PII агуулаагүй, бүрэн зохиомол. Эхний мөр толгой. Зөвхөн CSV-г кодын блокоор өг.
~~~

Хариу: одоогийн `users.csv`, шалгалт `results/check-v2.txt`.
