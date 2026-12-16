from playwright.sync_api import Page, expect

from conftest import marriage_form_data
from pages import MainPage, UserChoicePage, ServiceMarriageFormPage, CitizenForm, FinalPage, \
    ServiceBirthFormPage, ServiceDeathPage, UserForm


def test_main_page_open(page: Page):
    main = MainPage(page).open()
    main.should_be_opened()

def test_user_form_fill_for_marriage_registration(page, user_form_data, citizen_form_data, marriage_form_data, test_logger
                                                  ):
    try:
        test_logger.info("Открылась главная страница")
        main = MainPage(page).open()
        main.should_be_opened()

        test_logger.info("Выбираем войти как пользователь")
        main.click_user()
        user_form = UserForm(page)

        test_logger.info("Галочек успеха == 1")
        expect(user_form.success_mark).to_have_count(0)

        test_logger.info("Кнопка далее не доступна")
        expect(user_form.accept_button).to_be_disabled()

        test_logger.info("Заполняем данные формы")
        user_form.fill_user_form(**user_form_data)

        test_logger.info("Кнопка Далее активна")
        expect(user_form.accept_button).to_be_enabled()

        test_logger.info("Нажимаем далее и отправляем заполненную форму")
        user_form.to_accept_form()

        test_logger.info("Галочек успеха == 2")
        expect(user_form.success_mark).to_have_count(1)

        test_logger.info("Открылась страница выбора услуги")
        user_choice_page = UserChoicePage(page)
        user_choice_page.user_choice_page_should_be_opened()

        test_logger.info("Кнопка регистрации рождения видна")
        expect(user_choice_page.choose_birth_button).to_be_visible()

        test_logger.info("Кнопка регистрации смерти видна")
        expect(user_choice_page.choose_death_button).to_be_visible()

        test_logger.info("Кнопка регистрации брака видна")
        expect(user_choice_page.choose_marriage_button).to_be_visible()

        test_logger.info("Кнопка назад активна")
        expect(user_choice_page.return_button).to_be_enabled()

        test_logger.info("Кнопка закрыть активна")
        expect(user_choice_page.close_button).to_be_enabled()

        test_logger.info("Выбираем регистрацию брака")
        user_choice_page.chose_marriage()

        test_logger.info("Открылась форма для данных гражданина")
        citizen_data_form = CitizenForm(page)

        test_logger.info("Галочек успеха == 3")
        expect(user_form.success_mark).to_have_count(2)

        test_logger.info("Заголовок Вы выбрали услугу: Регистрация смерти виден")
        expect(citizen_data_form.subtitle_marriage).to_be_visible()

        test_logger.info("Заполняем форму")
        citizen_data_form.fill_citizen_form(**citizen_form_data)

        test_logger.info("Кнопка далее активна")
        expect(citizen_data_form.accept_button).to_be_enabled()

        test_logger.info("Нажимаем далее")
        citizen_data_form.to_accept_form()

        test_logger.info("Открылась страница данные услуги")
        marriage_data = ServiceMarriageFormPage(page)

        test_logger.info("Галочек успеха == 4")
        expect(user_form.success_mark).to_have_count(3)

        test_logger.info("Заполняем форму данные услуги: регистрация брака")
        marriage_data.marriage_spouse_form_fill(**marriage_form_data)

        test_logger.info("Кнопка Завершить доступна")
        expect(marriage_data.finish_button).to_be_enabled()

        test_logger.info("Нажимаем завершить")
        marriage_data.to_create_new_marriage_request()

        test_logger.info("Галочек успеха == 5")
        expect(user_form.success_mark).to_have_count(5)

        test_logger.info("Видна финальная страница")
        final_marriage_page = FinalPage(page)

        test_logger.info("Виден заголовок успеха")
        expect(final_marriage_page.success_header).to_be_visible()

        test_logger.info("Статус заявки на рассмотрении")
        expect(final_marriage_page.status_of_request).to_be_visible()

        test_logger.info("Кнопка закрыть доступна")
        expect(final_marriage_page.close_button).to_be_enabled()

        test_logger.info("Кнопка для нового запроса доступна")
        expect(final_marriage_page.new_request_button).to_be_enabled()

        test_logger.info("Кнопка обновления заявки доступна")
        expect(final_marriage_page.new_request_button).to_be_enabled()

        test_logger.info("Нажимаем кнопку закрыть")
        final_marriage_page.to_close_form()

        test_logger.info("Открылась главная страница")
        main.should_be_opened()
    except Exception:
        test_logger.exception("Тест упал")
        raise


def test_user_form_fill_for_birthday_registration(page: Page, user_form_data, birth_form_data, citizen_form_data, test_logger):
    try:
        test_logger.info("Открылась главная страница")
        main = MainPage(page).open()

        test_logger.info("Выбираем пойти как пользователь")
        main.click_user()
        user_form = UserForm(page)

        test_logger.info("Галочек успеха == 1")
        expect(user_form.success_mark).to_have_count(0)

        test_logger.info("Выбираем пойти как пользователь")
        expect(user_form.accept_button).to_be_disabled()

        test_logger.info("Заполняем данные формы")
        user_form.fill_user_form(**user_form_data)

        test_logger.info("Кнопка Далее активна")
        expect(user_form.accept_button).to_be_enabled()

        test_logger.info("Нажимаем далее и отправляем заполненную форму")
        user_form.to_accept_form()

        test_logger.info("Галочек успеха == 2")
        expect(user_form.success_mark).to_have_count(1)

        test_logger.info("Открылась страница выбора услуги")
        user_choice_page = UserChoicePage(page)
        user_choice_page.user_choice_page_should_be_opened()

        test_logger.info("Кнопка регистрации рождения видна")
        expect(user_choice_page.choose_birth_button).to_be_visible()

        test_logger.info("Кнопка регистрации смерти видна")
        expect(user_choice_page.choose_death_button).to_be_visible()

        test_logger.info("Кнопка регистрации брака видна")
        expect(user_choice_page.choose_marriage_button).to_be_visible()

        test_logger.info("Кнопка назад активна")
        expect(user_choice_page.return_button).to_be_enabled()

        test_logger.info("Кнопка закрыть активна")
        expect(user_choice_page.close_button).to_be_enabled()

        test_logger.info("Выбираем регистрацию рождения")
        user_choice_page.choose_birth()

        test_logger.info("Открылась форма для данных гражданина")
        citizen_data_form = CitizenForm(page)

        test_logger.info("Галочек успеха == 3")
        expect(user_form.success_mark).to_have_count(2)

        test_logger.info("Заголовок Вы выбрали услугу: Регистрация рождения виден")
        expect(citizen_data_form.subtitle_birth).to_be_visible()

        test_logger.info("Заполняем форму")
        citizen_data_form.fill_citizen_form(**citizen_form_data)

        test_logger.info("Кнопка далее активна")
        expect(citizen_data_form.accept_button).to_be_enabled()

        test_logger.info("Нажимаем далее")
        citizen_data_form.to_accept_form()

        test_logger.info("Открылась страница данные услуги")
        birth_data = ServiceBirthFormPage(page)

        test_logger.info("Галочек успеха == 4")
        expect(user_form.success_mark).to_have_count(3)

        test_logger.info("Заполняем форму данные услуги: рождение")
        birth_data.birth_form_fill(**birth_form_data)

        test_logger.info("Нажимаем завершить")
        birth_data.to_create_new_birth_request()

        test_logger.info("Галочек успеха == 5")
        expect(user_form.success_mark).to_have_count(5)

        test_logger.info("Видна финальная страница")
        final_birth_page = FinalPage(page)

        test_logger.info("Виден заголовок успеха")
        expect(final_birth_page.success_header).to_be_visible()

        test_logger.info("Статус заявки на рассмотрении")
        expect(final_birth_page.status_of_request).to_be_visible()

        test_logger.info("Кнопка закрыть доступна")
        expect(final_birth_page.close_button).to_be_enabled()

        test_logger.info("Кнопка для нового запроса доступна")
        expect(final_birth_page.new_request_button).to_be_enabled()

        test_logger.info("Кнопка обновления заявки доступна")
        expect(final_birth_page.new_request_button).to_be_enabled()

        test_logger.info("Нажимаем кнопку закрыть")
        final_birth_page.to_close_form()

        test_logger.info("Открылась главная страница")
        main.should_be_opened()
    except Exception:
        test_logger.exception("Тест упал")
        raise

def test_user_form_fill_for_death_registration(page, death_form_data, citizen_form_data, user_form_data, test_logger):
    try:
        test_logger.info("Открылась главная страница")
        main = MainPage(page).open()

        test_logger.info("Выбираем пойти как пользователь")
        main.click_user()
        user_form = UserForm(page)

        test_logger.info("Галочек успеха == 1")
        expect(user_form.success_mark).to_have_count(0)

        test_logger.info("Выбираем пойти как пользователь")
        expect(user_form.accept_button).to_be_disabled()

        test_logger.info("Заполняем данные формы")
        user_form.fill_user_form(**user_form_data)

        test_logger.info("Кнопка Далее активна")
        expect(user_form.accept_button).to_be_enabled()

        test_logger.info("Нажимаем далее и отправляем заполненную форму")
        user_form.to_accept_form()

        test_logger.info("Галочек успеха == 2")
        expect(user_form.success_mark).to_have_count(1)

        test_logger.info("Открылась страница выбора услуги")
        user_choice_page = UserChoicePage(page)
        user_choice_page.user_choice_page_should_be_opened()

        test_logger.info("Кнопка регистрации рождения видна")
        expect(user_choice_page.choose_birth_button).to_be_visible()

        test_logger.info("Кнопка регистрации смерти видна")
        expect(user_choice_page.choose_death_button).to_be_visible()

        test_logger.info("Кнопка регистрации брака видна")
        expect(user_choice_page.choose_marriage_button).to_be_visible()

        test_logger.info("Кнопка назад активна")
        expect(user_choice_page.return_button).to_be_enabled()

        test_logger.info("Кнопка закрыть активна")
        expect(user_choice_page.close_button).to_be_enabled()

        test_logger.info("Выбираем регистрацию смерти")
        user_choice_page.choose_death()

        test_logger.info("Открылась форма для данных гражданина")
        citizen_data_form = CitizenForm(page)

        test_logger.info("Галочек успеха == 3")
        expect(user_form.success_mark).to_have_count(2)

        test_logger.info("Заголовок Вы выбрали услугу: Регистрация смерти виден")
        expect(citizen_data_form.subtitle_death).to_be_visible()

        test_logger.info("Заполняем форму")
        citizen_data_form.fill_citizen_form(**citizen_form_data)

        test_logger.info("Кнопка далее активна")
        expect(citizen_data_form.accept_button).to_be_enabled()

        test_logger.info("Нажимаем далее")
        citizen_data_form.to_accept_form()

        test_logger.info("Открылась страница данные услуги")
        birth_data = ServiceDeathPage(page)

        test_logger.info("Галочек успеха == 4")
        expect(user_form.success_mark).to_have_count(3)

        test_logger.info("Заполняем форму данные услуги: смерть")
        birth_data.death_form_fill(**death_form_data)

        test_logger.info("Нажимаем завершить")
        birth_data.to_create_new_death_request()

        test_logger.info("Галочек успеха == 5")
        expect(user_form.success_mark).to_have_count(5)

        test_logger.info("Видна финальная страница")
        final_death_page = FinalPage(page)

        test_logger.info("Виден заголовок успеха")
        expect(final_death_page.success_header).to_be_visible()

        test_logger.info("Статус заявки на рассмотрении")
        expect(final_death_page.status_of_request).to_be_visible()

        test_logger.info("Кнопка закрыть доступна")
        expect(final_death_page.close_button).to_be_enabled()

        test_logger.info("Кнопка для нового запроса доступна")
        expect(final_death_page.new_request_button).to_be_enabled()

        test_logger.info("Кнопка обновления заявки доступна")
        expect(final_death_page.new_request_button).to_be_enabled()

        test_logger.info("Нажимаем кнопку закрыть")
        final_death_page.to_close_form()

        test_logger.info("Открылась главная страница")
        main.should_be_opened()
    except Exception:
        test_logger.exception("Тест упал")
        raise





















