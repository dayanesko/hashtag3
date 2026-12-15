"""The 20 evaluation texts with reference hashtags, and the manual evaluation of the
earlier version. Stored in Python so the app works even if the data/ folder is missing."""

SAMPLES = [{'reference': '#Italy #Travel #Rome #Florence #Venice #ItalianFood #HistoricalLandmarks #Sunsets '
               '#Architecture #Culture',
  'text': 'Last summer, I travelled to Italy and explored the beautiful streets of Rome, Florence, '
          'and Venice. I visited historical landmarks, tried traditional Italian food, and enjoyed '
          'watching sunsets near the canals. Every city had its own atmosphere, architecture, and '
          'culture. It was an unforgettable journey filled with new experiences and amazing '
          'memories.',
  'topic': 'Travel: trip to Italy'},
 {'reference': '#SustainableTourism #ResponsibleTravel #LocalCommunities #Nature #ReduceWaste '
               '#SingleUsePlastics #PublicTransportation #SupportLocalBusinesses #Environment '
               '#EcoFriendlyTravel',
  'text': 'Travelling responsibly means respecting local communities, protecting nature, and '
          'reducing unnecessary waste. Instead of choosing crowded tourist attractions, visitors '
          'can explore small villages, support local businesses, use public transportation, and '
          'avoid single-use plastics. Sustainable tourism allows people to discover new '
          'destinations without damaging the environment.',
  'topic': 'Travel: responsible tourism'},
 {'reference': '#Hiking #MountainSunrise #Sunrise #Summit #OutdoorAdventures #Forests #Nature '
               '#EarlyMorning #Achievement #Mountains',
  'text': 'Waking up at five in the morning was not easy, but the mountain sunrise made everything '
          'worthwhile. After several hours of hiking through rocky paths and beautiful forests, we '
          'finally reached the summit. The cold wind, breathtaking landscape, and feeling of '
          'achievement reminded me why I love outdoor adventures.',
  'topic': 'Travel: mountain hike'},
 {'reference': '#DigitalNomad #RemoteWork #Travel #WiFi #TimeZones #WorkLifeBalance #Deadlines '
               '#Discipline #Lifestyle #YoungProfessionals',
  'text': 'Being a digital nomad sounds exciting, but working remotely while travelling requires '
          'discipline. Finding reliable Wi-Fi, managing different time zones, and balancing '
          'deadlines with sightseeing can be challenging. However, the opportunity to experience '
          'different cultures while maintaining a career makes this lifestyle attractive to many '
          'young professionals.',
  'topic': 'Travel: digital nomad'},
 {'reference': '#ArtificialIntelligence #Education #PersonalizedLearning #IntelligentTutoring '
               '#Students #Feedback #CriticalThinking #DigitalLiteracy #IndependentThinking '
               '#AIinEducation',
  'text': 'Artificial intelligence is transforming education by providing personalized learning '
          'experiences. Students can use intelligent tutoring systems to understand difficult '
          'concepts, receive instant feedback, and practice at their own pace. However, schools '
          'must teach digital literacy and critical thinking to ensure that students use AI as a '
          'learning assistant rather than a replacement for independent thinking.',
  'topic': 'Technology: AI in education'},
 {'reference': '#SocialMedia #RecommendationAlgorithms #UserBehavior #Content #Privacy #ScreenTime '
               '#InformationBubbles #DigitalWellBeing #Algorithms #Creators',
  'text': 'Social media platforms use recommendation algorithms to analyze user behavior and '
          'predict what content people want to see. These systems can help users discover '
          'interesting videos, creators, and communities. At the same time, personalized '
          'recommendations may create information bubbles and encourage excessive screen time, '
          'raising questions about privacy and digital well-being.',
  'topic': 'Technology: recommendation algorithms'},
 {'reference': '#Robots #Automation #Hospitals #Factories #Warehouses #Productivity #Employment '
               '#Safety #Surgeons #Disabilities',
  'text': 'Robots are becoming increasingly common in hospitals, factories, warehouses, and even '
          'private homes. Modern machines can perform repetitive tasks, assist surgeons, and '
          'support people with disabilities. Although automation may improve productivity and '
          'safety, companies must consider its effects on employment and prepare workers for new '
          'professional opportunities.',
  'topic': 'Technology: robots and automation'},
 {'reference': '#OnlinePrivacy #Cybersecurity #PersonalInformation #TwoFactorAuthentication '
               '#StrongPasswords #MobileApplications #DigitalPayments #Phishing #SoftwareUpdates '
               '#SensitiveData',
  'text': 'Online privacy has become a major concern as people share personal information through '
          'mobile applications, websites, and digital payment systems. Weak passwords, suspicious '
          'emails, and unsecured networks can expose sensitive data. Using two-factor '
          'authentication, updating software, and avoiding unknown links are simple ways to '
          'improve cybersecurity.',
  'topic': 'Technology: online privacy'},
 {'reference': '#StrengthTraining #ResistanceExercises #MuscleStrength #BoneDensity #Posture '
               '#ProgressiveOverload #Recovery #Fitness #Workout #MetabolicHealth',
  'text': 'Strength training is beneficial for people of different ages and fitness levels. '
          'Regular resistance exercises can improve muscle strength, bone density, posture, and '
          'metabolic health. A balanced workout routine should include progressive overload, '
          'proper technique, sufficient recovery, and exercises targeting different muscle groups.',
  'topic': 'Health: strength training'},
 {'reference': '#Sleep #SleepQuality #Concentration #EmotionalRegulation #Recovery #Productivity '
               '#Bedtime #Caffeine #ScreenTime #Study',
  'text': 'Getting enough sleep is essential for concentration, emotional regulation, and physical '
          'recovery. People who regularly sacrifice rest to study or work may experience reduced '
          'productivity and difficulty remembering information. Maintaining a consistent bedtime, '
          'limiting caffeine in the evening, and reducing screen exposure before sleep can improve '
          'sleep quality.',
  'topic': 'Health: sleep'},
 {'reference': '#HealthyDiet #Nutrition #WholeGrains #Vegetables #Fruits #HealthyFats '
               '#EatingHabits #WeightLoss #Protein #BalancedDiet',
  'text': 'A healthy diet does not require eliminating entire food groups or following extreme '
          'restrictions. Eating a variety of vegetables, fruits, whole grains, protein sources, '
          'and healthy fats helps provide essential nutrients. Developing sustainable eating '
          'habits is generally more practical than following short-term diets that promise rapid '
          'weight loss.',
  'topic': 'Health: healthy diet'},
 {'reference': '#MentalHealth #WellBeing #Stigma #Anxiety #Stress #Burnout #Support #Friendships '
               '#CopingStrategies #EmotionalHealth',
  'text': 'Mental health is an important part of overall well-being, yet many people hesitate to '
          'discuss emotional difficulties because of social stigma. Stress, anxiety, and burnout '
          'can affect relationships, academic performance, and everyday activities. Access to '
          'professional support, supportive friendships, and healthy coping strategies can make a '
          'meaningful difference.',
  'topic': 'Health: mental health'},
 {'reference': '#PersonalFinance #Budgeting #FinancialGoals #EmergencyFund #Debt #Investing '
               '#Saving #FinancialStability #MoneyManagement #Planning',
  'text': 'Managing personal finances requires planning, discipline, and realistic financial '
          'goals. Creating a monthly budget helps individuals understand their spending habits and '
          'identify opportunities to save money. Building an emergency fund, paying off '
          'high-interest debt, and learning basic investment principles can contribute to '
          'long-term financial stability.',
  'topic': 'Business: personal finance'},
 {'reference': '#SmallBusiness #Entrepreneurship #BusinessModel #TargetAudience #CustomerFeedback '
               '#Startup #Competitors #OperationalCosts #ContinuousImprovement #Innovation',
  'text': 'Starting a small business involves more than having an innovative idea. Entrepreneurs '
          'need to understand their target audience, research competitors, develop a sustainable '
          'business model, and manage operational costs. Customer feedback and continuous '
          'improvement are particularly important during the early stages of building a successful '
          'company.',
  'topic': 'Business: starting a business'},
 {'reference': '#RemoteWork #Productivity #WorkLifeBalance #FlexibleSchedules #Teams '
               '#Communication #Management #InternationalTalent #Isolation #Commuting',
  'text': 'Remote work has changed how organizations manage employees and measure productivity. '
          'Flexible schedules can improve work-life balance, reduce commuting time, and attract '
          'international talent. Nevertheless, communication difficulties, isolation, and unclear '
          'boundaries between professional and personal life remain important challenges for '
          'remote teams.',
  'topic': 'Business: remote work'},
 {'reference': '#Inflation #RisingPrices #ConsumerSpending #Households #Economy #PricingStrategy '
               '#CustomerLoyalty #Businesses #ProductionCosts #Budgeting',
  'text': 'Rising prices influence how households make purchasing decisions. When inflation '
          'increases, consumers may reduce discretionary spending, compare prices more carefully, '
          'and prioritize essential goods. Businesses must adapt their pricing strategies while '
          'maintaining customer loyalty and controlling production costs in an increasingly '
          'competitive market.',
  'topic': 'Business: inflation'},
 {'reference': '#ClimateChange #Ecosystems #RisingTemperatures #SeaLevelRise #RenewableEnergy '
               '#Sustainability #Glaciers #Conservation #Environment #WeatherPatterns',
  'text': 'Climate change is affecting ecosystems, weather patterns, and communities around the '
          'world. Rising temperatures contribute to melting glaciers, heatwaves, droughts, and '
          'rising sea levels. Governments, businesses, and individuals can help reduce '
          'environmental damage through renewable energy, sustainable transportation, '
          'conservation, and responsible consumption.',
  'topic': 'Society: climate change'},
 {'reference': '#SmartCities #UrbanDevelopment #AffordableHousing #Transportation #Infrastructure '
               '#EnergyEfficiency #TrafficManagement #GreenSpaces #PublicServices #Communities',
  'text': 'As populations grow, cities face increasing pressure on housing, transportation, '
          'infrastructure, and public services. Smart city technologies can improve traffic '
          'management, energy efficiency, and waste collection. However, urban development should '
          'also prioritize affordable housing, green spaces, accessibility, and the needs of local '
          'communities.',
  'topic': 'Society: smart cities'},
 {'reference': '#PlasticPollution #MarineLife #Oceans #Recycling #Waste #Biodiversity #Ecosystems '
               '#CoastalCleanup #Environment #Packaging',
  'text': 'Plastic pollution is one of the major threats to marine ecosystems. Disposable '
          'packaging, fishing equipment, and poorly managed waste can enter rivers and oceans, '
          'harming marine animals and contaminating natural habitats. Reducing plastic '
          'consumption, improving recycling systems, and organizing coastal cleanups are important '
          'steps toward protecting ocean biodiversity.',
  'topic': 'Society: plastic pollution'},
 {'reference': '#CulturalDiversity #Languages #Traditions #Creativity #Migration '
               '#InternationalEducation #Inclusion #Communities #Discrimination '
               '#EqualOpportunities',
  'text': 'Cultural diversity enriches societies by bringing together different languages, '
          'traditions, perspectives, and forms of creativity. International education and '
          'migration create opportunities for people to exchange knowledge and develop '
          'intercultural understanding. At the same time, inclusive communities must address '
          'discrimination and ensure equal opportunities for individuals from different '
          'backgrounds.',
  'topic': 'Society: cultural diversity'}]

RESULTS = [{'concept_coverage': 0.4,
  'exact_matches': 3,
  'generated': '#EnjoyWatchingSunsetsNear, #BeautifulStreets, #Venice, #Florence, #LastSummer, '
               '#TraditionalItalian, #Rome',
  'generated_count': 7,
  'id': 1,
  'reference': '#Italy, #Travel, #Rome, #Florence, #Venice, #ItalianFood, #HistoricalLandmarks, '
               '#Sunsets, #Architecture, #Culture',
  'relevant_count': 7,
  'soft_f1': 0.57,
  'soft_precision': 1.0,
  'strict_f1': 0.35,
  'topic': 'Travel: trip to Italy'},
 {'concept_coverage': 0.5,
  'exact_matches': 3,
  'generated': '#SupportLocalBusinesses, #AvoidSingleUsePlastics, #RespectingLocal, '
               '#UnnecessaryWaste, #MeansRespecting, #Nature, #TouristAttractions, '
               '#SingleUsePlastics',
  'generated_count': 8,
  'id': 2,
  'reference': '#SustainableTourism, #ResponsibleTravel, #LocalCommunities, #Nature, #ReduceWaste, '
               '#SingleUsePlastics, #PublicTransportation, #SupportLocalBusinesses, #Environment, '
               '#EcoFriendlyTravel',
  'relevant_count': 7,
  'soft_f1': 0.64,
  'soft_precision': 0.88,
  'strict_f1': 0.33,
  'topic': 'Travel: responsible tourism'},
 {'concept_coverage': 0.5,
  'exact_matches': 2,
  'generated': '#LoveOutdoorAdventures, #MountainSunrise, #Worthwhile, #OutdoorAdventures, '
               '#BeautifulForests, #Five',
  'generated_count': 6,
  'id': 3,
  'reference': '#Hiking, #MountainSunrise, #Sunrise, #Summit, #OutdoorAdventures, #Forests, '
               '#Nature, #EarlyMorning, #Achievement, #Mountains',
  'relevant_count': 4,
  'soft_f1': 0.57,
  'soft_precision': 0.67,
  'strict_f1': 0.25,
  'topic': 'Travel: mountain hike'},
 {'concept_coverage': 0.5,
  'exact_matches': 2,
  'generated': '#RequiresDiscipline, #SoundsExciting, #DigitalNomad, #NomadSounds, #ReliableWiFi, '
               '#LifestyleAttractive, #YoungProfessionals',
  'generated_count': 7,
  'id': 4,
  'reference': '#DigitalNomad, #RemoteWork, #Travel, #WiFi, #TimeZones, #WorkLifeBalance, '
               '#Deadlines, #Discipline, #Lifestyle, #YoungProfessionals',
  'relevant_count': 5,
  'soft_f1': 0.59,
  'soft_precision': 0.71,
  'strict_f1': 0.24,
  'topic': 'Travel: digital nomad'},
 {'concept_coverage': 0.5,
  'exact_matches': 4,
  'generated': '#ArtificialIntelligence, #Experiences, #UnderstandDifficult, #IntelligentTutoring, '
               '#IndependentThinking, #CriticalThinking, #DifficultConcepts, #InstantFeedback',
  'generated_count': 8,
  'id': 5,
  'reference': '#ArtificialIntelligence, #Education, #PersonalizedLearning, #IntelligentTutoring, '
               '#Students, #Feedback, #CriticalThinking, #DigitalLiteracy, #IndependentThinking, '
               '#AIinEducation',
  'relevant_count': 7,
  'soft_f1': 0.64,
  'soft_precision': 0.88,
  'strict_f1': 0.44,
  'topic': 'Technology: AI in education'},
 {'concept_coverage': 0.3,
  'exact_matches': 3,
  'generated': '#Recommendation, #MediaPlatforms, #UserBehavior, #SocialMedia, #AnalyzeUser, '
               '#Predict, #Content, #DiscoverInteresting',
  'generated_count': 8,
  'id': 6,
  'reference': '#SocialMedia, #RecommendationAlgorithms, #UserBehavior, #Content, #Privacy, '
               '#ScreenTime, #InformationBubbles, #DigitalWellBeing, #Algorithms, #Creators',
  'relevant_count': 6,
  'soft_f1': 0.43,
  'soft_precision': 0.75,
  'strict_f1': 0.33,
  'topic': 'Technology: recommendation algorithms'},
 {'concept_coverage': 0.5,
  'exact_matches': 4,
  'generated': '#Warehouses, #Hospitals, #Factories, #Common, #ProfessionalOpportunities, '
               '#AlthoughAutomation, #Robots, #PerformRepetitive',
  'generated_count': 8,
  'id': 7,
  'reference': '#Robots, #Automation, #Hospitals, #Factories, #Warehouses, #Productivity, '
               '#Employment, #Safety, #Surgeons, #Disabilities',
  'relevant_count': 7,
  'soft_f1': 0.64,
  'soft_precision': 0.88,
  'strict_f1': 0.44,
  'topic': 'Technology: robots and automation'},
 {'concept_coverage': 0.3,
  'exact_matches': 2,
  'generated': '#AvoidUnknownLinks, #MobileApplications, #DigitalPayment, #OnlinePrivacy, '
               '#SharePersonal, #MajorConcern, #Websites, #Become',
  'generated_count': 8,
  'id': 8,
  'reference': '#OnlinePrivacy, #Cybersecurity, #PersonalInformation, #TwoFactorAuthentication, '
               '#StrongPasswords, #MobileApplications, #DigitalPayments, #Phishing, '
               '#SoftwareUpdates, #SensitiveData',
  'relevant_count': 6,
  'soft_f1': 0.43,
  'soft_precision': 0.75,
  'strict_f1': 0.22,
  'topic': 'Technology: online privacy'},
 {'concept_coverage': 0.5,
  'exact_matches': 3,
  'generated': '#StrengthTraining, #Beneficial, #ResistanceExercises, #ProgressiveOverload, '
               '#SufficientRecovery, #RegularResistance, #IncludeProgressive, #ExercisesTargeting',
  'generated_count': 8,
  'id': 9,
  'reference': '#StrengthTraining, #ResistanceExercises, #MuscleStrength, #BoneDensity, #Posture, '
               '#ProgressiveOverload, #Recovery, #Fitness, #Workout, #MetabolicHealth',
  'relevant_count': 6,
  'soft_f1': 0.6,
  'soft_precision': 0.75,
  'strict_f1': 0.33,
  'topic': 'Health: strength training'},
 {'concept_coverage': 0.5,
  'exact_matches': 3,
  'generated': '#Sleep, #EmotionalRegulation, #PhysicalRecovery, #Concentration, #Essential, '
               '#DifficultyRemembering, #ConsistentBedtime',
  'generated_count': 7,
  'id': 10,
  'reference': '#Sleep, #SleepQuality, #Concentration, #EmotionalRegulation, #Recovery, '
               '#Productivity, #Bedtime, #Caffeine, #ScreenTime, #Study',
  'relevant_count': 6,
  'soft_f1': 0.63,
  'soft_precision': 0.86,
  'strict_f1': 0.35,
  'topic': 'Health: sleep'},
 {'concept_coverage': 0.3,
  'exact_matches': 1,
  'generated': '#RequireEliminating, #ExtremeRestrictions, #EliminatingEntire, #HealthyDiet, '
               '#EntireFood, #EssentialNutrients, #SustainableEating, #ProvideEssential, '
               '#ShortTermDiets',
  'generated_count': 9,
  'id': 11,
  'reference': '#HealthyDiet, #Nutrition, #WholeGrains, #Vegetables, #Fruits, #HealthyFats, '
               '#EatingHabits, #WeightLoss, #Protein, #BalancedDiet',
  'relevant_count': 6,
  'soft_f1': 0.41,
  'soft_precision': 0.67,
  'strict_f1': 0.11,
  'topic': 'Health: healthy diet'},
 {'concept_coverage': 0.4,
  'exact_matches': 0,
  'generated': '#EmotionalDifficulties, #OverallWellBeing, #DiscussEmotional, #SocialStigma, '
               '#Hesitate, #SupportiveFriendships, #MeaningfulDifference, #AcademicPerformance',
  'generated_count': 8,
  'id': 12,
  'reference': '#MentalHealth, #WellBeing, #Stigma, #Anxiety, #Stress, #Burnout, #Support, '
               '#Friendships, #CopingStrategies, #EmotionalHealth',
  'relevant_count': 6,
  'soft_f1': 0.52,
  'soft_precision': 0.75,
  'strict_f1': 0.0,
  'topic': 'Health: mental health'},
 {'concept_coverage': 0.4,
  'exact_matches': 1,
  'generated': '#RealisticFinancial, #PersonalFinances, #RequiresPlanning, #FinancesRequires, '
               '#Discipline, #FinancialGoals, #IndividualsUnderstand, #InvestmentPrinciples, '
               '#IdentifyOpportunities',
  'generated_count': 9,
  'id': 13,
  'reference': '#PersonalFinance, #Budgeting, #FinancialGoals, #EmergencyFund, #Debt, #Investing, '
               '#Saving, #FinancialStability, #MoneyManagement, #Planning',
  'relevant_count': 6,
  'soft_f1': 0.5,
  'soft_precision': 0.67,
  'strict_f1': 0.11,
  'topic': 'Business: personal finance'},
 {'concept_coverage': 0.6,
  'exact_matches': 4,
  'generated': '#ContinuousImprovement, #InnovativeIdea, #ManageOperational, #CustomerFeedback, '
               '#BusinessInvolves, #TargetAudience, #OperationalCosts',
  'generated_count': 7,
  'id': 14,
  'reference': '#SmallBusiness, #Entrepreneurship, #BusinessModel, #TargetAudience, '
               '#CustomerFeedback, #Startup, #Competitors, #OperationalCosts, '
               '#ContinuousImprovement, #Innovation',
  'relevant_count': 6,
  'soft_f1': 0.71,
  'soft_precision': 0.86,
  'strict_f1': 0.47,
  'topic': 'Business: starting a business'},
 {'concept_coverage': 0.7,
  'exact_matches': 2,
  'generated': '#MeasureProductivity, #OrganizationsManage, #ManageEmployees, '
               '#CommunicationDifficulties, #AttractInternational, #FlexibleSchedules, '
               '#InternationalTalent, #ImproveWorkLife',
  'generated_count': 8,
  'id': 15,
  'reference': '#RemoteWork, #Productivity, #WorkLifeBalance, #FlexibleSchedules, #Teams, '
               '#Communication, #Management, #InternationalTalent, #Isolation, #Commuting',
  'relevant_count': 7,
  'soft_f1': 0.78,
  'soft_precision': 0.88,
  'strict_f1': 0.22,
  'topic': 'Business: remote work'},
 {'concept_coverage': 0.4,
  'exact_matches': 1,
  'generated': '#PricesInfluence, #Households, #Decisions, #PrioritizeEssential, '
               '#DiscretionarySpending, #InflationIncreases, #ReduceDiscretionary',
  'generated_count': 7,
  'id': 16,
  'reference': '#Inflation, #RisingPrices, #ConsumerSpending, #Households, #Economy, '
               '#PricingStrategy, #CustomerLoyalty, #Businesses, #ProductionCosts, #Budgeting',
  'relevant_count': 5,
  'soft_f1': 0.51,
  'soft_precision': 0.71,
  'strict_f1': 0.12,
  'topic': 'Business: inflation'},
 {'concept_coverage': 0.6,
  'exact_matches': 3,
  'generated': '#WeatherPatterns, #Ecosystems, #TemperaturesContribute, '
               '#SustainableTransportation, #ResponsibleConsumption, #ReduceEnvironmental, '
               '#EnvironmentalDamage, #RenewableEnergy',
  'generated_count': 8,
  'id': 17,
  'reference': '#ClimateChange, #Ecosystems, #RisingTemperatures, #SeaLevelRise, #RenewableEnergy, '
               '#Sustainability, #Glaciers, #Conservation, #Environment, #WeatherPatterns',
  'relevant_count': 8,
  'soft_f1': 0.75,
  'soft_precision': 1.0,
  'strict_f1': 0.33,
  'topic': 'Society: climate change'},
 {'concept_coverage': 0.5,
  'exact_matches': 5,
  'generated': '#IncreasingPressure, #PopulationsGrow, #Transportation, #Infrastructure, '
               '#PrioritizeAffordable, #FaceIncreasing, #TrafficManagement, #AffordableHousing, '
               '#EnergyEfficiency',
  'generated_count': 9,
  'id': 18,
  'reference': '#SmartCities, #UrbanDevelopment, #AffordableHousing, #Transportation, '
               '#Infrastructure, #EnergyEfficiency, #TrafficManagement, #GreenSpaces, '
               '#PublicServices, #Communities',
  'relevant_count': 8,
  'soft_f1': 0.64,
  'soft_precision': 0.89,
  'strict_f1': 0.53,
  'topic': 'Society: smart cities'},
 {'concept_coverage': 0.4,
  'exact_matches': 2,
  'generated': '#Oceans, #PlasticPollution, #MarineEcosystems, #MajorThreats, '
               '#DisposablePackaging, #PlasticConsumption, #TowardProtecting, #NaturalHabitats',
  'generated_count': 8,
  'id': 19,
  'reference': '#PlasticPollution, #MarineLife, #Oceans, #Recycling, #Waste, #Biodiversity, '
               '#Ecosystems, #CoastalCleanup, #Environment, #Packaging',
  'relevant_count': 7,
  'soft_f1': 0.55,
  'soft_precision': 0.88,
  'strict_f1': 0.22,
  'topic': 'Society: plastic pollution'},
 {'concept_coverage': 0.4,
  'exact_matches': 4,
  'generated': '#CulturalDiversity, #DiversityEnriches, #EnrichesSocieties, #Perspectives, '
               '#Creativity, #Traditions, #Together, #Languages',
  'generated_count': 8,
  'id': 20,
  'reference': '#CulturalDiversity, #Languages, #Traditions, #Creativity, #Migration, '
               '#InternationalEducation, #Inclusion, #Communities, #Discrimination, '
               '#EqualOpportunities',
  'relevant_count': 7,
  'soft_f1': 0.55,
  'soft_precision': 0.88,
  'strict_f1': 0.44,
  'topic': 'Society: cultural diversity'}]
