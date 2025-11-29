// Top 200 languages for learning/practice
export const languages = [
  // Major World Languages
  'English', 'Spanish', 'French', 'German', 'Italian', 'Portuguese', 'Russian', 
  'Japanese', 'Chinese', 'Mandarin', 'Cantonese', 'Korean', 'Arabic', 'Hindi', 
  'Turkish', 'Polish', 'Dutch', 'Swedish', 'Norwegian', 'Danish', 'Finnish',
  'Greek', 'Czech', 'Romanian', 'Hungarian', 'Bulgarian', 'Croatian', 'Serbian',
  'Slovak', 'Slovenian', 'Ukrainian', 'Belarusian', 'Lithuanian', 'Latvian',
  'Estonian', 'Icelandic', 'Irish', 'Welsh', 'Scottish Gaelic', 'Catalan',
  'Basque', 'Galician', 'Maltese', 'Luxembourgish', 'Albanian', 'Macedonian',
  'Bosnian', 'Montenegrin', 'Moldovan', 'Georgian', 'Armenian', 'Azerbaijani',
  'Kazakh', 'Kyrgyz', 'Uzbek', 'Tajik', 'Turkmen', 'Mongolian', 'Tibetan',
  
  // Southeast Asian Languages
  'Vietnamese', 'Thai', 'Burmese', 'Khmer', 'Lao', 'Malay', 'Indonesian',
  'Tagalog', 'Filipino', 'Javanese', 'Sundanese', 'Cebuano', 'Ilocano',
  'Hiligaynon', 'Waray', 'Kapampangan', 'Pangasinan', 'Bikol', 'Maranao',
  'Tausug', 'Chavacano', 'Aklanon', 'Ifugao', 'Kankanaey', 'Ivatan',
  
  // African Languages
  'Swahili', 'Hausa', 'Yoruba', 'Igbo', 'Zulu', 'Xhosa', 'Afrikaans',
  'Amharic', 'Somali', 'Oromo', 'Kikuyu', 'Luhya', 'Luo', 'Kalenjin',
  'Kamba', 'Gusii', 'Meru', 'Mijikenda', 'Taita', 'Pokomo', 'Rendille',
  'Samburu', 'Turkana', 'Maasai', 'Kisii', 'Kuria', 'Suba',
  
  // Middle Eastern & South Asian Languages
  'Hebrew', 'Persian', 'Farsi', 'Urdu', 'Bengali', 'Punjabi', 'Gujarati',
  'Marathi', 'Tamil', 'Telugu', 'Kannada', 'Malayalam', 'Odia', 'Assamese',
  'Nepali', 'Sinhala', 'Sinhalese', 'Pashto', 'Kurdish', 'Balochi', 'Sindhi',
  'Kashmiri', 'Konkani', 'Bodo', 'Dogri', 'Maithili', 'Santhali',
  'Sanskrit', 'Pali', 'Awadhi', 'Bhojpuri', 'Rajasthani', 'Haryanvi',
  'Braj', 'Bundeli', 'Chhattisgarhi', 'Garhwali', 'Kumaoni', 'Magahi',
  'Malvi', 'Mewari', 'Nimadi', 'Shekhawati', 'Bagri', 'Banjari', 'Bhili',
  'Gondi', 'Khandeshi', 'Korku', 'Nihali', 'Varhadi', 'Ahirani', 'Dangi',
  'Gamit', 'Rathwi', 'Saurashtra', 'Vadvali', 'Vagri', 'Wagdi', 'Bhatri',
  'Halbi', 'Korwa', 'Kurukh', 'Malto', 'Mundari', 'Sora',
  
  // Northeast Indian Languages
  'Garo', 'Khasi', 'Mizo', 'Karbi', 'Tiwa', 'Dimasa', 'Rabha', 'Koch', 'Deori',
  'Mising', 'Apatani', 'Adi', 'Nishi', 'Tagin', 'Galo', 'Nyishi', 'Aka', 'Miji',
  'Sherdukpen', 'Bugun', 'Hruso', 'Koro', 'Milang', 'Puroik', 'Sulung', 'Wancho',
  'Nocte', 'Tangsa', 'Tutsa', 'Singpho', 'Tai Phake', 'Tai Aiton', 'Tai Khamti',
  'Tai Turung', 'Tai Ahom', 'Meitei', 'Bishnupriya', 'Manipuri', 'Thadou', 'Paite',
  'Hmar', 'Zou', 'Kom', 'Gangte', 'Simte', 'Vaiphei', 'Chin', 'Kuki',
  'Ao', 'Angami', 'Sema', 'Lotha', 'Sangtam', 'Yimchunger', 'Chakhesang', 'Pochuri',
  'Rengma', 'Zeme', 'Liangmai', 'Rongmei', 'Inpui', 'Thangal', 'Maring', 'Mao',
  'Poumai', 'Tangkhul', 'Koireng', 'Aimol', 'Chothe', 'Monsang', 'Moyon', 'Lamkang',
  'Anal',
  
  // South Indian Languages
  'Tulu', 'Kodava', 'Beary', 'Coorgi', 'Toda', 'Kota', 'Badaga', 'Kurumba',
  'Irula', 'Paniya', 'Mullu Kurumba', 'Betta Kurumba', 'Jenu Kuruba', 'Soliga',
  'Hakki Pikki', 'Yerava', 'Urali', 'Mannan', 'Muthuvan', 'Malayarayan', 'Paliyan',
  'Kanikkaran', 'Kadar', 'Cholanaikkan', 'Kattunaikkan', 'Pathiya', 'Koraga',
  
  // Constructed & Classical Languages
  'Esperanto', 'Latin', 'Ancient Greek', 'Old English', 'Old Norse',
  
  // Additional Regional Languages
  'Brahui', 'Shina', 'Khowar', 'Wakhi', 'Burushaski', 'Goan Konkani', 'Malvani'
]

// Helper function to check if a string is a valid language (with fuzzy matching)
export const isValidLanguage = (query) => {
  if (!query || !query.trim()) return { valid: false, language: null }
  
  const normalizedQuery = query.trim().toLowerCase()
  
  // Exact match
  const exactMatch = languages.find(
    lang => lang.toLowerCase() === normalizedQuery
  )
  if (exactMatch) {
    return { valid: true, language: exactMatch }
  }
  
  // Fuzzy match for minor spelling mistakes (Levenshtein distance)
  const fuzzyMatch = findFuzzyMatch(normalizedQuery, languages)
  if (fuzzyMatch) {
    return { valid: true, language: fuzzyMatch }
  }
  
  return { valid: false, language: null }
}

// Calculate Levenshtein distance for fuzzy matching
const levenshteinDistance = (str1, str2) => {
  const matrix = []
  const len1 = str1.length
  const len2 = str2.length
  
  if (len1 === 0) return len2
  if (len2 === 0) return len1
  
  for (let i = 0; i <= len2; i++) {
    matrix[i] = [i]
  }
  
  for (let j = 0; j <= len1; j++) {
    matrix[0][j] = j
  }
  
  for (let i = 1; i <= len2; i++) {
    for (let j = 1; j <= len1; j++) {
      if (str2.charAt(i - 1) === str1.charAt(j - 1)) {
        matrix[i][j] = matrix[i - 1][j - 1]
      } else {
        matrix[i][j] = Math.min(
          matrix[i - 1][j - 1] + 1,
          matrix[i][j - 1] + 1,
          matrix[i - 1][j] + 1
        )
      }
    }
  }
  
  return matrix[len2][len1]
}

// Find fuzzy match with reasonable spelling mistakes (max 2 character differences for short words, 3 for longer)
const findFuzzyMatch = (query, languageList) => {
  let bestMatch = null
  let minDistance = Infinity
  const maxDistance = query.length <= 5 ? 2 : query.length <= 8 ? 3 : 4
  
  for (const lang of languageList) {
    const langLower = lang.toLowerCase()
    const distance = levenshteinDistance(query, langLower)
    
    // Also check if query is a substring or language is a substring
    if (langLower.includes(query) || query.includes(langLower)) {
      if (distance < minDistance) {
        minDistance = distance
        bestMatch = lang
      }
    } else if (distance <= maxDistance && distance < minDistance) {
      minDistance = distance
      bestMatch = lang
    }
  }
  
  return minDistance <= maxDistance ? bestMatch : null
}
