import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    debug: true,
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false,
    },
    resources: {
      en: {
        translation: {
          // Navbar
          home: 'Home',
          services: 'Services',
          chatbot: 'Chatbot',
          contact: 'Contact',
          login: 'Login',
        }
      },
      ar: {
        translation: {
          // Navbar
          home: 'الرئيسية',
          services: 'الخدمات',
          chatbot: 'المساعد الآلي',
          contact: 'اتصل بنا',
          login: 'تسجيل الدخول',
        }
      }
    }
  });

export default i18n;
