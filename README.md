<<<<<<< HEAD
# Test Cases: Yandex Passport Login sahifasi

**Feature:** Authentication  
**Story:** Login page (`https://passport.yandex.ru/auth`)  
**Framework:** Playwright + pytest + Allure

---

## TC-01: Login sahifasi to‘g‘ri ochiladi

| Field      | Value                     |
|-----------|---------------------------|
| ID        | TC-01                     |
| Label/Tag | `smoke`                   |
| Priority  | High                      |
| Test      | `test_login_page_opens`   |

**Preconditions:** Browser ochiq, user authorized emas.

**Steps:**
1. `https://passport.yandex.ru/auth` sahifasini oching.

**Expected Result:**
- Login input field (`data-testid="text-field-input"`) sahifada ko‘rinadi.
- “Dалее / Next” tugmasi (`data-testid="add-user-next"`) sahifada ko‘rinadi.

---

## TC-02: Sahifa title qismida “Авторизация” mavjud

| Field      | Value              |
|-----------|---------------------|
| ID        | TC-02               |
| Label/Tag | `smoke`             |
| Priority  | High                |
| Test      | `test_page_title`   |

**Preconditions:** Login sahifasi ochilgan.

**Steps:**
1. `https://passport.yandex.ru/auth` sahifasini oching.
2. Tab title ni oling (`page.title()`).

**Expected Result:**
- Sahifa title qismida `Авторизация` so‘zi mavjud.

---

## TC-03: Sahifa URL to‘g‘ri

| Field      | Value           |
|-----------|------------------|
| ID        | TC-03            |
| Label/Tag | `smoke`          |
| Priority  | High             |
| Test      | `test_page_url`  |

**Preconditions:** Login sahifasi ochilgan.

**Steps:**
1. `https://passport.yandex.ru/auth` sahifasini oching.
2. Current URL ni oling (`page.url`).

**Expected Result:**
- Current URL `passport.yandex.ru` satrini o‘z ichiga oladi.

---

## TC-04: Ro‘yxatdan o‘tish (Register) linki ko‘rinadi

| Field      | Value                     |
|-----------|----------------------------|
| ID        | TC-04                      |
| Label/Tag | `smoke`                    |
| Priority  | Medium                     |
| Test      | `test_register_link_visible` |

**Preconditions:** Login sahifasi ochilgan.

**Steps:**
1. `https://passport.yandex.ru/auth` sahifasini oching.

**Expected Result:**
- “Зарегистрироваться / Register” linki (`data-testid="add-user-create"`) sahifada visible bo‘ladi.

---

## TC-05: Bo‘sh login — validation error chiqadi

| Field      | Value                        |
|-----------|-------------------------------|
| ID        | TC-05                         |
| Label/Tag | `negative`                    |
| Priority  | High                          |
| Test      | `test_empty_login_shows_error` |

**Preconditions:** Login sahifasi ochilgan, login field bo‘sh.

**Steps:**
1. `https://passport.yandex.ru/auth` sahifasini oching.
2. Login inputga hech narsa kiritmang.
3. “Dалее / Next” tugmasini bosing.

**Expected Result:**
- Validation error elementi (`data-testid="field-error"`) 5 sekund ichida visible bo‘ladi.

---

## TC-06: Noto‘g‘ri (invalid) loginlar — error chiqadi

| Field      | Value                         |
|-----------|--------------------------------|
| ID        | TC-06                          |
| Label/Tag | `negative`                     |
| Priority  | High                           |
| Test      | `test_invalid_login_shows_error` |

**Preconditions:** Login sahifasi ochilgan.

**Test Data (parameterized):**

| # | Login                                | Description                          |
|---|--------------------------------------|--------------------------------------|
| 1 | `this_login_does_not_exist_xyz_12345` | Mavjud bo‘lmagan login               |
| 2 | `user name`                          | Login ichida bo‘sh joy (space)       |
| 3 | `user@`                              | `@` bor, lekin domen yo‘q            |
| 4 | `!@#$%`                              | Faqat special belgilar               |

**Steps (har bir login uchun takrorlanadi):**
1. `https://passport.yandex.ru/auth` sahifasini oching.
2. Test data’dagi loginni inputga kiriting.
3. “Dалее / Next” tugmasini bosing.

**Expected Result:**
- Error elementi (`data-testid="field-error"`) har bir invalid login uchun ko‘rinadi.

---

## TC-07: To‘g‘ri login — password stepga o‘tadi

| Field      | Value                                  |
|-----------|-----------------------------------------|
| ID        | TC-07                                   |
| Label/Tag | `regression`                            |
| Priority  | Critical                                 |
| Test      | `test_valid_login_proceeds_to_password` |

**Preconditions:** Login sahifasi ochilgan. `yandex` akkaunti mavjud (public account sifatida tekshiruv).

**Test Data:**
- Login: `yandex`

**Steps:**
1. `https://passport.yandex.ru/auth` sahifasini oching.
2. Login inputga `yandex` ni kiriting.
3. “Dалее / Next” tugmasini bosing.

**Expected Result:**
- Password input field (`data-testid="text-field-input"`) 10 sekund ichida visible bo‘ladi.
- Sahifa password kiritish bosqichiga o‘tadi.

---

## Coverage Matrix

| TC    | Scope / Area                          | Label/Tag   | Priority  |
|-------|----------------------------------------|------------|-----------|
| TC-01 | UI elementlar ko‘rinishi               | smoke      | High      |
| TC-02 | Sahifa title tekshiruvi                | smoke      | High      |
| TC-03 | URL tekshiruvi                         | smoke      | High      |
| TC-04 | Register link ko‘rinishi               | smoke      | Medium    |
| TC-05 | Bo‘sh login validation                 | negative   | High      |
| TC-06 | Invalid login formatlari validation    | negative   | High      |
| TC-07 | Positive login flow (password step)    | regression | Critical  |
=======
# yandex-passport-login-automation
aqa
>>>>>>> 8629bc4df2da98ca98bb7a0a1b59396e8fb371fd
