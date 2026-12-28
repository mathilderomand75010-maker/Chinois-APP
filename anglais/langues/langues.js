// Langues des parents : les consignes, traductions, pages parents et la voix qui les lit passent dans la langue choisie.
// L'enfant apprend toujours l'anglais : le contenu appris ne change jamais.
// Pour ajouter une langue : une ligne ici, un fichier langues/xx.js (TRADUCTIONS + SONS_LANGUE, fabriqué par outils/langues.py).
var LANGUES = {
  fr: { nom: 'Français', drapeau: '🇫🇷', code: 'fr-FR', voix: 'fr-FR-VivienneMultilingualNeural' },
  en: { nom: 'English', drapeau: '🇬🇧', code: 'en-GB', voix: 'en-GB-SoniaNeural' },
  es: { nom: 'Español', drapeau: '🇪🇸', code: 'es-ES', voix: 'es-ES-ElviraNeural' },
  pt: { nom: 'Português', drapeau: '🇵🇹', code: 'pt-PT', voix: 'pt-PT-RaquelNeural' },
  ar: { nom: 'العربية', drapeau: '🇸🇦', code: 'ar-SA', voix: 'ar-SA-ZariyahNeural', rtl: true },
  zh: { nom: '中文', drapeau: '🇨🇳', code: 'zh-CN', voix: 'zh-CN-XiaoxiaoNeural' },
  ja: { nom: '日本語', drapeau: '🇯🇵', code: 'ja-JP', voix: 'ja-JP-NanamiNeural' }
};
// Réglage gardé sur le téléphone sous la clé « parents » (préfixe anglais_, à part de l'appli de chinois)
var LANGUE_PARENTS = (function () { try { var l = JSON.parse(localStorage.getItem('anglais_parents')); return LANGUES[l] ? l : 'fr'; } catch (e) { return 'fr'; } })();
var TRADUCTIONS = {}, SONS_LANGUE = [], GAINS_LANGUE = '';
if (LANGUE_PARENTS !== 'fr') document.write('<script src="langues/' + LANGUE_PARENTS + '.js"><\/script>');
