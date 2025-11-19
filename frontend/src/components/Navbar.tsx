import { useTranslation } from 'react-i18next';

const Navbar = () => {
    const { t, i18n } = useTranslation();

    const changeLanguage = (lng: string) => {
        i18n.changeLanguage(lng);
        document.documentElement.dir = i18n.dir();
    };

    return (
        <nav className="bg-gray-800 p-4 text-white">
            <div className="container mx-auto flex justify-between">
                <div className="flex space-x-4">
                    <a href="#" className="hover:bg-gray-700 px-3 py-2 rounded">{t('home')}</a>
                    <a href="#" className="hover:bg-gray-700 px-3 py-2 rounded">{t('services')}</a>
                    <a href="#" className="hover:bg-gray-700 px-3 py-2 rounded">{t('chatbot')}</a>
                    <a href="#" className="hover:bg-gray-700 px-3 py-2 rounded">{t('contact')}</a>
                </div>
                <div className="flex space-x-4">
                    <button onClick={() => changeLanguage('en')} className="hover:bg-gray-700 px-3 py-2 rounded">English</button>
                    <button onClick={() => changeLanguage('ar')} className="hover:bg-gray-700 px-3 py-2 rounded">العربية</button>
                    <a href="#" className="hover:bg-gray-700 px-3 py-2 rounded">{t('login')}</a>
                </div>
            </div>
        </nav>
    );
};

export default Navbar;
