import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false,
    },
    resources: {
      en: {
        translation: {
          app_name: 'AgroVision AI',
          tagline: 'Futuristic Crop Protection',
          weather: 'Weather Analysis',
          image: 'Upload Image',
          soil: 'Soil Prediction',
          risk: 'Risk Level',
          confidence: 'Confidence',
          treatment: 'Treatment',
          upload_desc: 'Scan crops with advanced AI',
        }
      },
      hi: {
        translation: {
          app_name: 'एग्रोविज़न एआई',
          tagline: 'भविष्यवादी फसल सुरक्षा',
          weather: 'मौसम विश्लेषण',
          image: 'तस्वीर अपलोड करें',
          soil: 'मिट्टी की जांच',
          risk: 'जोखिम स्तर',
          confidence: 'आत्मविश्वास',
          treatment: 'उपचार',
          upload_desc: 'एआई के साथ फसलों को स्कैन करें',
        }
      },
      te: {
        translation: {
          app_name: 'అగ్రోవిజన్ AI',
          tagline: 'భవిష్యత్ పంట రక్షణ',
          weather: 'వాతావరణ విశ్లేషణ',
          image: 'చిత్రాన్ని అప్‌లోడ్ చేయండి',
          soil: 'నేల విశ్లేషణ',
          risk: 'ప్రమాద స్థాయి',
          confidence: 'విశ్వాసం',
          treatment: 'చికిత్స',
          upload_desc: 'AI తో పంటలను స్కాన్ చేయండి',
        }
      }
    }
  });

export default i18n;
