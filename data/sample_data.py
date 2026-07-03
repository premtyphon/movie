"""Sample dataset bootstrapper.

The project is designed to run immediately after cloning. If a dataset is not
available, this module creates a compact but varied movie catalog that exercises
the recommendation algorithms.
"""

from __future__ import annotations

import pandas as pd

from utils.config import DATASET_PATH


SAMPLE_MOVIES = [
    (1, "The Matrix", "Sci-Fi", "Wachowskis", "Keanu Reeves Laurence Fishburne Carrie-Anne Moss", "A hacker discovers reality is a simulated system and joins a rebellion.", 1999, 8.7, 1920000),
    (2, "Inception", "Sci-Fi Thriller", "Christopher Nolan", "Leonardo DiCaprio Joseph Gordon-Levitt Elliot Page", "A skilled thief enters dreams to plant an idea in a corporate heir.", 2010, 8.8, 2450000),
    (3, "Interstellar", "Sci-Fi Drama", "Christopher Nolan", "Matthew McConaughey Anne Hathaway Jessica Chastain", "Explorers travel through a wormhole to save humanity from a dying Earth.", 2014, 8.7, 2100000),
    (4, "The Dark Knight", "Action Crime", "Christopher Nolan", "Christian Bale Heath Ledger Aaron Eckhart", "Batman faces an anarchic criminal mastermind threatening Gotham.", 2008, 9.0, 2850000),
    (5, "Parasite", "Thriller Drama", "Bong Joon Ho", "Song Kang-ho Choi Woo-shik Park So-dam", "A poor family infiltrates a wealthy household with unexpected consequences.", 2019, 8.5, 980000),
    (6, "Spirited Away", "Animation Fantasy", "Hayao Miyazaki", "Rumi Hiiragi Miyu Irino Mari Natsuki", "A young girl navigates a magical bathhouse to rescue her parents.", 2001, 8.6, 850000),
    (7, "Coco", "Animation Family", "Lee Unkrich", "Anthony Gonzalez Gael Garcia Bernal Benjamin Bratt", "A young musician enters the Land of the Dead to discover family truth.", 2017, 8.4, 620000),
    (8, "The Social Network", "Biography Drama", "David Fincher", "Jesse Eisenberg Andrew Garfield Justin Timberlake", "The turbulent founding of a global social media company.", 2010, 7.8, 760000),
    (9, "Moneyball", "Biography Sports", "Bennett Miller", "Brad Pitt Jonah Hill Philip Seymour Hoffman", "A baseball manager uses data analytics to build a competitive team.", 2011, 7.6, 480000),
    (10, "Whiplash", "Drama Music", "Damien Chazelle", "Miles Teller J.K. Simmons Melissa Benoist", "An ambitious drummer trains under an abusive jazz instructor.", 2014, 8.5, 980000),
    (11, "La La Land", "Romance Music", "Damien Chazelle", "Ryan Gosling Emma Stone John Legend", "An actress and jazz musician pursue love and dreams in Los Angeles.", 2016, 8.0, 690000),
    (12, "Arrival", "Sci-Fi Drama", "Denis Villeneuve", "Amy Adams Jeremy Renner Forest Whitaker", "A linguist decodes alien communication after mysterious spacecraft arrive.", 2016, 7.9, 790000),
    (13, "Blade Runner 2049", "Sci-Fi Mystery", "Denis Villeneuve", "Ryan Gosling Harrison Ford Ana de Armas", "A replicant officer uncovers a secret that could destabilize society.", 2017, 8.0, 680000),
    (14, "Dune", "Sci-Fi Adventure", "Denis Villeneuve", "Timothee Chalamet Rebecca Ferguson Oscar Isaac", "A gifted young noble navigates politics and prophecy on a desert planet.", 2021, 8.0, 880000),
    (15, "Her", "Romance Sci-Fi", "Spike Jonze", "Joaquin Phoenix Scarlett Johansson Amy Adams", "A lonely writer develops a relationship with an intelligent operating system.", 2013, 8.0, 660000),
    (16, "The Grand Budapest Hotel", "Comedy Adventure", "Wes Anderson", "Ralph Fiennes Tony Revolori Saoirse Ronan", "A hotel concierge and lobby boy become entangled in theft and inheritance.", 2014, 8.1, 900000),
    (17, "Knives Out", "Mystery Comedy", "Rian Johnson", "Daniel Craig Ana de Armas Chris Evans", "A detective investigates the suspicious death of a wealthy novelist.", 2019, 7.9, 780000),
    (18, "The Imitation Game", "Biography Drama", "Morten Tyldum", "Benedict Cumberbatch Keira Knightley Matthew Goode", "Alan Turing helps crack wartime encryption while facing social persecution.", 2014, 8.0, 830000),
    (19, "Hidden Figures", "Biography Drama", "Theodore Melfi", "Taraji P. Henson Octavia Spencer Janelle Monae", "Black women mathematicians help NASA during the space race.", 2016, 7.8, 260000),
    (20, "The Martian", "Sci-Fi Adventure", "Ridley Scott", "Matt Damon Jessica Chastain Kristen Wiig", "An astronaut stranded on Mars engineers a plan to survive.", 2015, 8.0, 940000),
    (21, "Mad Max: Fury Road", "Action Adventure", "George Miller", "Tom Hardy Charlize Theron Nicholas Hoult", "Rebels flee across a desert wasteland in a relentless chase.", 2015, 8.1, 1100000),
    (22, "John Wick", "Action Thriller", "Chad Stahelski", "Keanu Reeves Michael Nyqvist Alfie Allen", "A retired assassin returns to the underworld for revenge.", 2014, 7.4, 750000),
    (23, "The Lord of the Rings: Fellowship", "Fantasy Adventure", "Peter Jackson", "Elijah Wood Ian McKellen Viggo Mortensen", "A fellowship forms to destroy a powerful ring.", 2001, 8.9, 2050000),
    (24, "Harry Potter and the Sorcerer's Stone", "Fantasy Family", "Chris Columbus", "Daniel Radcliffe Emma Watson Rupert Grint", "A young wizard begins school and discovers his destiny.", 2001, 7.6, 900000),
    (25, "The Prestige", "Mystery Drama", "Christopher Nolan", "Christian Bale Hugh Jackman Scarlett Johansson", "Rival magicians escalate obsession and deception.", 2006, 8.5, 1450000),
    (26, "Gone Girl", "Thriller Mystery", "David Fincher", "Ben Affleck Rosamund Pike Neil Patrick Harris", "A disappearance exposes a marriage shaped by media and manipulation.", 2014, 8.1, 1100000),
    (27, "Zodiac", "Crime Mystery", "David Fincher", "Jake Gyllenhaal Mark Ruffalo Robert Downey Jr.", "Investigators and journalists obsess over a serial killer case.", 2007, 7.7, 620000),
    (28, "The Big Short", "Biography Comedy", "Adam McKay", "Christian Bale Steve Carell Ryan Gosling", "Investors spot the housing market collapse before the financial crisis.", 2015, 7.8, 510000),
    (29, "Inside Out", "Animation Family", "Pete Docter", "Amy Poehler Phyllis Smith Bill Hader", "Emotions guide a young girl through a difficult move.", 2015, 8.1, 820000),
    (30, "Soul", "Animation Drama", "Pete Docter", "Jamie Foxx Tina Fey Graham Norton", "A jazz musician explores purpose after an unexpected accident.", 2020, 8.0, 390000),
    (31, "The Queen's Gambit", "Drama Sport", "Scott Frank", "Anya Taylor-Joy Bill Camp Marielle Heller", "A chess prodigy battles addiction and ambition while rising to fame.", 2020, 8.5, 550000),
    (32, "Black Mirror: Bandersnatch", "Sci-Fi Mystery", "David Slade", "Fionn Whitehead Will Poulter Asim Chaudhry", "A programmer building an interactive game questions control and reality.", 2018, 7.1, 140000),
    (33, "Chef", "Comedy Drama", "Jon Favreau", "Jon Favreau Sofia Vergara John Leguizamo", "A chef launches a food truck and reconnects with creativity and family.", 2014, 7.3, 240000),
    (34, "Ford v Ferrari", "Biography Action", "James Mangold", "Matt Damon Christian Bale Jon Bernthal", "Engineers and drivers build a race car to challenge Ferrari.", 2019, 8.1, 480000),
    (35, "The Pursuit of Happyness", "Biography Drama", "Gabriele Muccino", "Will Smith Jaden Smith Thandiwe Newton", "A struggling salesman fights homelessness while chasing a finance career.", 2006, 8.0, 560000),
    (36, "A Beautiful Mind", "Biography Drama", "Ron Howard", "Russell Crowe Jennifer Connelly Ed Harris", "A mathematician balances genius, love, and mental illness.", 2001, 8.2, 980000),
    (37, "Ex Machina", "Sci-Fi Thriller", "Alex Garland", "Domhnall Gleeson Alicia Vikander Oscar Isaac", "A programmer evaluates a humanoid AI inside an isolated facility.", 2014, 7.7, 620000),
    (38, "The Founder", "Biography Drama", "John Lee Hancock", "Michael Keaton Nick Offerman John Carroll Lynch", "A salesman transforms a burger restaurant into a global franchise.", 2016, 7.2, 180000),
    (39, "Up", "Animation Adventure", "Pete Docter", "Ed Asner Jordan Nagai Christopher Plummer", "An elderly widower and young scout travel by balloon to South America.", 2009, 8.3, 1120000),
    (40, "The Wolf of Wall Street", "Biography Comedy", "Martin Scorsese", "Leonardo DiCaprio Jonah Hill Margot Robbie", "A stockbroker's excess-fueled rise and fall exposes financial corruption.", 2013, 8.2, 1550000),
    
    # Hollywood (10 Movies)
    (41, "The Shawshank Redemption", "Hollywood Drama", "Frank Darabont", "Tim Robbins Morgan Freeman", "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.", 1994, 9.3, 2520000),
    (42, "The Godfather", "Hollywood Crime Drama", "Francis Ford Coppola", "Marlon Brando Al Pacino James Caan", "The aging patriarch of an organized crime dynasty transfers control of his empire to his reluctant son.", 1972, 9.2, 1910000),
    (43, "Pulp Fiction", "Hollywood Crime Thriller", "Quentin Tarantino", "John Travolta Uma Thurman Samuel L. Jackson", "The lives of two mob hitmen, a boxer, a gangster, and a pair of bandits intertwine in tales of violence.", 1994, 8.9, 2100000),
    (44, "Forrest Gump", "Hollywood Romance Drama", "Robert Zemeckis", "Tom Hanks Robin Wright Gary Sinise", "The history of the United States unfolds from the perspective of an Alabama man with an IQ of 75.", 1994, 8.8, 2130000),
    (45, "Gladiator", "Hollywood Action Adventure", "Ridley Scott", "Russell Crowe Joaquin Phoenix Connie Nielsen", "A former Roman General sets out to exact vengeance against the corrupt emperor who murdered his family.", 2000, 8.5, 1530000),
    (46, "The Dark Knight Rises", "Hollywood Action Crime", "Christopher Nolan", "Christian Bale Tom Hardy Anne Hathaway", "Eight years after the Joker's reign of anarchy, Batman is forced from his exile to defend Gotham.", 2012, 8.4, 1740000),
    (47, "Avatar", "Hollywood Sci-Fi Adventure", "James Cameron", "Sam Worthington Zoe Saldana Sigourney Weaver", "A paraplegic Marine dispatched to the moon Pandora becomes torn between orders and protecting a new world.", 2009, 7.9, 1340000),
    (48, "Titanic", "Hollywood Romance Drama", "James Cameron", "Leonardo DiCaprio Kate Winslet Billy Zane", "A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard the ill-fated Titanic.", 1997, 7.9, 1200000),
    (49, "Joker", "Hollywood Drama Thriller", "Todd Phillips", "Joaquin Phoenix Robert De Niro Zazie Beetz", "A failed stand-up comedian driven insane turns to a life of crime and chaos in Gotham City.", 2019, 8.4, 1350000),
    (50, "The Avengers", "Hollywood Action Sci-Fi", "Joss Whedon", "Robert Downey Jr. Chris Evans Scarlett Johansson", "Earth's mightiest heroes must come together to stop Loki and his alien army from enslaving humanity.", 2012, 8.0, 1420000),

    # Bollywood (10 Movies)
    (51, "3 Idiots", "Bollywood Comedy Drama", "Rajkumar Hirani", "Aamir Khan Madhavan Sharman Joshi", "Two friends search for their long-lost companion, recalling their college days of unconventional thinking.", 2009, 8.4, 410000),
    (52, "Dangal", "Bollywood Biography Sports", "Nitesh Tiwari", "Aamir Khan Sakshi Tanwar Fatima Sana Shaikh", "A former wrestler struggles to train his two daughters for Commonwealth Games glory against societal odds.", 2016, 8.3, 310000),
    (53, "Lagaan", "Bollywood Drama Sports", "Ashutosh Gowariker", "Aamir Khan Gracy Singh Rachel Shelley", "In Victorian India, a young farmer accepts a cricket challenge from British officers to escape tax burdens.", 2001, 8.1, 120000),
    (54, "Sholay", "Bollywood Action Adventure", "Ramesh Sippy", "Amitabh Bachchan Dharmendra Hema Malini", "A former police officer hires two outlaws to capture a notorious bandit who murdered his family.", 1975, 8.1, 98000),
    (55, "Dilwale Dulhania Le Jayenge", "Bollywood Romance Drama", "Aditya Chopra", "Shah Rukh Khan Kajol Amrish Puri", "A young man and woman fall in love during a European vacation, and he must win her traditional family.", 1995, 8.0, 110000),
    (56, "My Name Is Khan", "Bollywood Drama Romance", "Karan Johar", "Shah Rukh Khan Kajol Jimmy Sheirgill", "An Indian Muslim man with Asperger's syndrome embarks on a journey across America to meet the President.", 2010, 7.9, 140000),
    (57, "Gangs of Wasseypur", "Bollywood Crime Thriller", "Anurag Kashyap", "Manoj Bajpayee Nawazuddin Siddiqui Richa Chadda", "A deadly three-generation coal mafia feud ignites severe gang warfare in Wasseypur.", 2012, 8.2, 95000),
    (58, "Zindagi Na Milegi Dobara", "Bollywood Drama Comedy", "Zoya Akhtar", "Hrithik Roshan Farhan Akhtar Abhay Deol", "Three friends decide to turn their fantasy bachelor road trip into reality, rediscovering themselves.", 2011, 8.2, 130000),
    (59, "Swades", "Bollywood Drama Biography", "Ashutosh Gowariker", "Shah Rukh Khan Gayatri Joshi Kishori Ballal", "A successful Indian NASA scientist returns to an Indian village to find his childhood nanny and roots.", 2004, 8.2, 88000),
    (60, "Bajrangi Bhaijaan", "Bollywood Drama Action", "Kabir Khan", "Salman Khan Harshaali Malhotra Kareena Kapoor", "An Indian man with a magnanimous heart takes a young mute Pakistani girl back to her homeland.", 2015, 8.1, 102000),

    # Sandalwood (10 Movies)
    (61, "K.G.F: Chapter 1", "Sandalwood Action Crime", "Prashanth Neel", "Yash Srinidhi Shetty Ramachandra Raju", "Rocky, a young man seeking power to fulfill a promise, enters the brutal Kolar Gold Fields.", 2018, 8.2, 150000),
    (62, "K.G.F: Chapter 2", "Sandalwood Action Drama", "Prashanth Neel", "Yash Sanjay Dutt Raveena Tandon", "The blood-drenched land of Kolar Gold Fields has a new overlord now, Rocky, who strikes fear in enemies.", 2022, 8.3, 180000),
    (63, "Kantara", "Sandalwood Action Fantasy", "Rishab Shetty", "Rishab Shetty Sapthami Gowda Kishore", "A champion Kaadubettu Shiva fights for his land and community, invoking ancient demigod legends.", 2022, 8.3, 120000),
    (64, "Charlie 777", "Sandalwood Drama Adventure", "Kiranraj K", "Rakshit Shetty Sangeetha Sringeri Charlie", "A lonely and negative man finds redirection and joy when a stray labrador puppy enters his life.", 2022, 8.8, 75000),
    (65, "Lucia", "Sandalwood Sci-Fi Thriller", "Pawan Kumar", "Sathish Ninasam Sruthi Hariharan", "An usher suffering from insomnia takes a drug that creates parallel dreams, blurring reality.", 2013, 8.0, 32000),
    (66, "Ulidavaru Kandanthe", "Sandalwood Crime Drama", "Rakshit Shetty", "Rakshit Shetty Kishore Sheetal Shetty", "A journalist searches for the truth behind a murder, with the story retold from five perspectives.", 2014, 8.4, 28000),
    (67, "Rangitaranga", "Sandalwood Mystery Thriller", "Anup Bhandari", "Nirup Bhandari Radhika Chetan Avantika Shetty", "A novelist and his wife move back to her ancestral village, where mysterious events expose secrets.", 2015, 8.2, 21000),
    (68, "Kirik Party", "Sandalwood Comedy Romance", "Rishab Shetty", "Rakshit Shetty Rashmika Mandanna Samyuktha Hegde", "A group of engineering students navigate romance, friendships, and their transition into adulthood.", 2016, 8.3, 62000),
    (69, "Mungaru Male", "Sandalwood Romance Drama", "Yogaraj Bhat", "Ganesh Sanjana Gandhi Anant Nag", "Preetham falls deeply in love with Nandini in the rain, but discovers she is betrothed to another.", 2006, 8.2, 55000),
    (70, "Bangarada Manushya", "Sandalwood Drama Family", "Siddalingaiah", "Rajkumar Bharathi Srinath", "An educated city dweller returns to the village, transforming the farming community through labor.", 1972, 8.8, 30000),

    # Hollywood Expansion (40 Movies)
    (71, "Schindler's List", "Hollywood Biography Drama", "Steven Spielberg", "Liam Neeson Ben Kingsley Ralph Fiennes", "In German-occupied Poland during WWII, industrialist Oskar Schindler becomes concerned for his Jewish workforce.", 1993, 9.0, 1400000),
    (72, "The Godfather Part II", "Hollywood Crime Drama", "Francis Ford Coppola", "Al Pacino Robert De Niro Robert Duvall", "The early life and career of Vito Corleone in 1920s New York City is portrayed, while his son Michael expands the syndicate.", 1972, 9.0, 1300000),
    (73, "12 Angry Men", "Hollywood Drama Crime", "Sidney Lumet", "Henry Fonda Lee J. Cobb Martin Balsam", "A jury holdout attempts to prevent a miscarriage of justice by forcing his colleagues to reconsider the evidence.", 1957, 9.0, 800000),
    (74, "The Lord of the Rings: The Return of the King", "Hollywood Fantasy Adventure", "Peter Jackson", "Elijah Wood Viggo Mortensen Ian McKellen", "Gandalf and Aragorn lead the World of Men against Sauron's army to draw his gaze from Frodo and Sam.", 2003, 9.0, 1900000),
    (75, "Fight Club", "Hollywood Drama Thriller", "David Fincher", "Brad Pitt Edward Norton Helena Bonham Carter", "An insomniac office worker and a devil-may-care soap maker form an underground fight club that evolves into something much more.", 1999, 8.8, 2200000),
    (76, "Goodfellas", "Hollywood Crime Biography", "Martin Scorsese", "Robert De Niro Ray Liotta Joe Pesci", "The story of Henry Hill and his life in the mob, covering his relationship with his wife Karen Hill and his mob partners.", 1990, 8.7, 1200000),
    (77, "Star Wars: Episode V - The Empire Strikes Back", "Hollywood Sci-Fi Adventure", "Irvin Kershner", "Mark Hamill Harrison Ford Carrie Fisher", "After the Rebels are brutally overpowered by the Empire on the ice planet Hoth, Luke Skywalker begins Jedi training.", 1980, 8.7, 1300000),
    (78, "One Flew Over the Cuckoo's Nest", "Hollywood Drama", "Milos Forman", "Jack Nicholson Louise Fletcher Michael Berryman", "A criminal pleads insanity and is admitted to a mental institution, where he rebels against the oppressive head nurse.", 1975, 8.7, 1000000),
    (79, "Se7en", "Hollywood Mystery Crime", "David Fincher", "Morgan Freeman Brad Pitt Kevin Spacey", "Two detectives, a rookie and a veteran, hunt a serial killer who uses the seven deadly sins as his motives.", 1995, 8.6, 1700000),
    (80, "It's a Wonderful Life", "Hollywood Family Drama", "Frank Capra", "James Stewart Donna Reed Lionel Barrymore", "An angel is sent from Heaven to help a desperately frustrated businessman by showing what life would be without him.", 1946, 8.6, 450000),
    (81, "The Silence of the Lambs", "Hollywood Thriller Crime", "Jonathan Demme", "Jodie Foster Anthony Hopkins Scott Glenn", "A young FBI cadet must receive the help of an incarcerated and manipulative cannibal killer to catch another serial killer.", 1991, 8.6, 1450000),
    (82, "Saving Private Ryan", "Hollywood Biography History", "Steven Spielberg", "Tom Hanks Matt Damon Edward Burns", "Following the Normandy Landings, a group of US soldiers go behind enemy lines to retrieve a paratrooper whose brothers have been killed.", 1998, 8.6, 1400000),
    (83, "Life Is Beautiful", "Hollywood Drama Romance", "Roberto Benigni", "Roberto Benigni Nicoletta Braschi Giorgio Cantarini", "When an open-minded Jewish librarian and his son become victims of the Holocaust, he uses humor to protect his son.", 1997, 8.6, 700000),
    (84, "The Green Mile", "Hollywood Drama Crime", "Frank Darabont", "Tom Hanks Michael Clarke Duncan David Morse", "The lives of guards on Death Row are affected by one of their charges: a black man accused of murder with a special gift.", 1999, 8.6, 1300000),
    (85, "Star Wars: Episode IV - A New Hope", "Hollywood Sci-Fi Adventure", "George Lucas", "Mark Hamill Harrison Ford Carrie Fisher", "Luke Skywalker joins forces with a Jedi Knight, a cocky pilot, a Wookiee and two droids to save the galaxy from the Death Star.", 1977, 8.6, 1400000),
    (86, "City of God", "Hollywood Crime Drama", "Fernando Meirelles", "Alexandre Rodrigues Leandro Firmino Phellipe Haagensen", "In the slums of Rio de Janeiro, two kids' paths diverge: one struggles to become a photographer, the other a kingpin.", 2002, 8.6, 780000),
    (87, "Seven Samurai", "Hollywood Action Drama", "Akira Kurosawa", "Toshiro Mifune Takashi Shimura Keiko Tsushima", "A poor village under threat by bandits recruits seven unemployed samurai to protect them during the harvest.", 1954, 8.6, 350000),
    (88, "Back to the Future", "Hollywood Sci-Fi Comedy", "Robert Zemeckis", "Michael J. Fox Christopher Lloyd Lea Thompson", "Marty McFly, a 17-year-old high school student, is accidentally sent thirty years into the past in a time-traveling DeLorean.", 1985, 8.5, 1200000),
    (89, "The Lion King", "Hollywood Animation Family", "Roger Allers", "Matthew Broderick Jeremy Irons James Earl Jones", "A young lion prince is cast out of his pride by his cruel uncle, who claims he killed his father, but later returns.", 1994, 8.5, 1080000),
    (90, "Gladiator II", "Hollywood Action Drama", "Ridley Scott", "Paul Mescal Pedro Pascal Denzel Washington", "Years after witnessing the death of Maximus, Lucius is forced to enter the Colosseum after his home is conquered.", 2024, 7.2, 500000),
    (91, "Oppenheimer", "Hollywood Biography Drama", "Christopher Nolan", "Cillian Murphy Emily Blunt Matt Damon", "The story of American scientist J. Robert Oppenheimer and his role in the development of the atomic bomb.", 2023, 8.4, 750000),
    (92, "Barbie", "Hollywood Comedy Fantasy", "Greta Gerwig", "Margot Robbie Ryan Gosling America Ferrera", "Stereotypical Barbie experiences a full-on existential crisis and must travel to the real world to find herself.", 2023, 6.9, 900000),
    (93, "Dune: Part Two", "Hollywood Sci-Fi Adventure", "Denis Villeneuve", "Timothee Chalamet Zendaya Rebecca Ferguson", "Paul Atreides unites with Chani and the Fremen while seeking revenge against the conspirators who destroyed his family.", 2024, 8.6, 800000),
    (94, "Spider-Man: Into the Spider-Verse", "Hollywood Animation Action", "Bob Persichetti", "Shameik Moore Jake Johnson Hailee Steinfeld", "Teen Miles Morales becomes the Spider-Man of his universe and must join with five spider-powered individuals to stop a threat.", 2018, 8.4, 980000),
    (95, "Avengers: Endgame", "Hollywood Action Sci-Fi", "Anthony Russo Joe Russo", "Robert Downey Jr. Chris Evans Scarlett Johansson", "After the devastating events of Infinity War, the universe is in ruins. The Avengers assemble to undo Thanos' actions.", 2019, 8.4, 1250000),
    (96, "Avengers: Infinity War", "Hollywood Action Sci-Fi", "Anthony Russo Joe Russo", "Robert Downey Jr. Chris Hemsworth Mark Ruffalo", "The Avengers and their allies must be willing to sacrifice all in an attempt to defeat the powerful Thanos.", 2018, 8.4, 1150000),
    (97, "Django Unchained", "Hollywood Western Drama", "Quentin Tarantino", "Jamie Foxx Christoph Waltz Leonardo DiCaprio", "With the help of a German bounty-hunter, a freed slave sets out to rescue his wife from a brutal Mississippi plantation.", 2012, 8.4, 1500000),
    (98, "Joker: Folie a Deux", "Hollywood Drama Musical", "Todd Phillips", "Joaquin Phoenix Lady Gaga Brendan Gleeson", "Failed comedian Arthur Fleck meets the love of his life, Harley Quinn, while incarcerated at Arkham State Hospital.", 2024, 5.3, 300000),
    (99, "The Truman Show", "Hollywood Comedy Drama", "Peter Weir", "Jim Carrey Laura Linney Noah Emmerich", "An insurance salesman discovers his entire life is actually a highly orchestrated reality TV show.", 1998, 8.2, 1100000),
    (100, "The Sixth Sense", "Hollywood Mystery Thriller", "M. Night Shyamalan", "Bruce Willis Haley Joel Osment Toni Collette", "A child psychologist treats a frightened, confused boy who can perceive and communicate with spirits.", 1999, 8.2, 980000),
    (101, "Alien", "Hollywood Sci-Fi Horror", "Ridley Scott", "Sigourney Weaver Tom Skerritt John Hurt", "The crew of a commercial spacecraft encounters a deadly, highly aggressive extraterrestrial life form.", 1979, 8.5, 900000),
    (102, "Aliens", "Hollywood Sci-Fi Action", "James Cameron", "Sigourney Weaver Michael Biehn Carrie Henn", "Decades after her first encounter, Ellen Ripley returns to the alien planet with a team of colonial marines.", 1986, 8.4, 750000),
    (103, "The Terminator", "Hollywood Sci-Fi Action", "James Cameron", "Arnold Schwarzenegger Linda Hamilton Michael Biehn", "A cyborg assassin is sent back in time to murder a woman whose unborn son will lead humanity against machines.", 1984, 8.1, 850000),
    (104, "Terminator 2: Judgment Day", "Hollywood Sci-Fi Action", "James Cameron", "Arnold Schwarzenegger Linda Hamilton Edward Furlong", "A reprogrammed cyborg is sent to protect the young John Connor from a highly advanced shape-shifting terminator.", 1991, 8.6, 1150000),
    (105, "Jurassic Park", "Hollywood Sci-Fi Adventure", "Steven Spielberg", "Sam Neill Laura Dern Jeff Goldblum", "A pragmatic paleontologist visiting an almost complete theme park is tasked with protecting kids during a power failure.", 1993, 8.2, 1050000),
    (106, "Die Hard", "Hollywood Action Thriller", "John McTiernan", "Bruce Willis Alan Rickman Bonnie Bedelia", "An NYPD officer tries to save his wife and several others taken hostage by German terrorists during a Christmas party.", 1988, 8.2, 880000),
    (107, "Heat", "Hollywood Action Crime", "Michael Mann", "Al Pacino Robert De Niro Val Kilmer", "A group of high-end professional thieves start to feel the heat from the LAPD when they leave a clue at a heist.", 1995, 8.3, 700000),
    (108, "Shutter Island", "Hollywood Mystery Thriller", "Martin Scorsese", "Leonardo DiCaprio Mark Ruffalo Ben Kingsley", "In 1954, a U.S. Marshal investigates the disappearance of a murderer who escaped from a hospital for the criminally insane.", 2010, 8.2, 1350000),
    (109, "Catch Me If You Can", "Hollywood Biography Crime", "Steven Spielberg", "Leonardo DiCaprio Tom Hanks Christopher Walken", "A seasoned FBI agent pursues Frank Abagnale Jr., who, before his 19th birthday, forged millions of dollars in checks.", 2002, 8.1, 1050000),
    (110, "The Departed", "Hollywood Crime Thriller", "Martin Scorsese", "Leonardo DiCaprio Matt Damon Jack Nicholson", "An undercover cop and a mole in the police force attempt to identify each other while infiltrating an Irish gang.", 2006, 8.5, 1300000),

    # Bollywood Expansion (30 Movies)
    (111, "Dil Chahta Hai", "Bollywood Drama Romance", "Farhan Akhtar", "Aamir Khan Saif Ali Khan Akshaye Khanna", "Three inseparable childhood friends discover that their distinct characters threaten their tight bond.", 2001, 8.1, 95000),
    (112, "Rang De Basanti", "Bollywood Drama History", "Rakeysh Omprakash Mehra", "Aamir Khan Siddharth Kunal Kapoor Sharman Joshi", "A young English filmmaker casts a group of students in her docudrama about Indian freedom fighters.", 2006, 8.1, 120000),
    (113, "Shershaah", "Bollywood Biography Action", "Vishnuvardhan", "Sidharth Malhotra Kiara Advani Shiv Panditt", "The life of Indian Army Captain Vikram Batra, who was awarded the Param Vir Chakra for his actions during the Kargil War.", 2021, 8.4, 150000),
    (114, "Queen", "Bollywood Comedy Drama", "Vikas Bahl", "Kangana Ranaut Rajkummar Rao Lisa Haydon", "A Delhi girl from a traditional family goes on her honeymoon to Paris and Amsterdam by herself after her wedding is called off.", 2013, 8.1, 85000),
    (115, "Drishyam", "Bollywood Crime Thriller", "Nishikant Kamat", "Ajay Devgn Tabu Shriya Saran", "A cable provider desperately tries to protect his family from police persecution after they commit an accidental crime.", 2015, 8.2, 140000),
    (116, "Uri: The Surgical Strike", "Bollywood Action Drama", "Aditya Dhar", "Vicky Kaushal Paresh Rawal Yami Gautam", "A multi-chaptered story of the surgical strikes carried out by the Indian army against suspected militant bases.", 2019, 8.2, 110000),
    (117, "Barfi!", "Bollywood Comedy Romance", "Anurag Basu", "Ranbir Kapoor Priyanka Chopra Ileana D'Cruz", "Three young people learn that love can neither be defined by society nor bound by normal communication.", 2012, 8.1, 78000),
    (118, "Andhadhun", "Bollywood Mystery Thriller", "Sriram Raghavan", "Ayushmann Khurrana Tabu Radhika Apte", "A blind pianist's life takes a series of bizarre turns after he accidentally witnesses the murder of a former actor.", 2018, 8.2, 105000),
    (119, "Tumbbad", "Bollywood Horror Fantasy", "Rahi Anil Barve", "Sohum Shah Jyoti Malshe Rudra Soni", "A mythological story about a goddess who created the universe, and a family who builds a shrine for her greedy firstborn.", 2018, 8.2, 60000),
    (120, "Article 15", "Bollywood Drama Crime", "Anubhav Sinha", "Ayushmann Khurrana Nassar Manoj Pahwa", "An upright police officer launches a massive crusade against caste-based discrimination and violence in rural India.", 2019, 8.1, 55000),
    (121, "Pink", "Bollywood Drama Thriller", "Aniruddha Roy Chowdhury", "Amitabh Bachchan Taapsee Pannu Kirti Kulhari", "When three young women are implicated in a crime, a retired lawyer with bipolar disorder steps in to defend them.", 2016, 8.1, 62000),
    (122, "Chak De! India", "Bollywood Sports Drama", "Shimit Amin", "Shah Rukh Khan Vidya Malvade Sagarika Ghatge", "A former hockey star, accused of betraying his country, returns to coach the Indian women's national team to redemption.", 2007, 8.1, 95000),
    (123, "Special 26", "Bollywood Crime Drama", "Neeraj Pandey", "Akshay Kumar Anupam Kher Manoj Bajpayee", "A group of con artists rob rich businessmen and politicians by posing as CBI or Income Tax officers.", 2013, 8.0, 72000),
    (124, "Paan Singh Tomar", "Bollywood Biography Crime", "Tigmanshu Dhulia", "Irrfan Khan Mahie Gill Vipin Sharma", "The story of an Indian soldier and athlete who won gold medals at the National Games, but was forced to become a bandit.", 2012, 8.2, 45000),
    (125, "Haider", "Bollywood Drama Action", "Vishal Bhardwaj", "Shahid Kapoor Tabu Kay Kay Menon", "A young man returns to Kashmir during the peak of conflict to find answers about his father's disappearance.", 2014, 8.0, 58000),
    (126, "Bajirao Mastani", "Bollywood Romance History", "Sanjay Leela Bhansali", "Ranveer Singh Deepika Padukone Priyanka Chopra", "An epic historical romance between the Maratha Peshwa Bajirao I and his second wife Mastani, a warrior princess.", 2015, 7.2, 90000),
    (127, "Padmaavat", "Bollywood Drama History", "Sanjay Leela Bhansali", "Deepika Padukone Ranveer Singh Shahid Kapoor", "The story of Queen Padmavati, who commits self-immolation to protect her honor from the tyrannical invader Alauddin Khalji.", 2018, 7.0, 110000),
    (128, "Kabhi Khushi Kabhie Gham", "Bollywood Drama Romance", "Karan Johar", "Amitabh Bachchan Shah Rukh Khan Kajol", "An aristocratic family faces a severe rift when their adopted son marries a middle-class woman.", 2001, 7.4, 180000),
    (129, "Kuch Kuch Hota Hai", "Bollywood Romance Drama", "Karan Johar", "Shah Rukh Khan Kajol Rani Mukerji", "A young girl receives letters from her deceased mother, telling her to reunite her father with his college best friend.", 1998, 7.5, 160000),
    (130, "Om Shanti Om", "Bollywood Comedy Romance", "Farah Khan", "Shah Rukh Khan Deepika Padukone Arjun Rampal", "A young aspiring actor in the 1970s is murdered, but is reincarnated in the modern era to avenge his love's death.", 2007, 6.7, 120000),
    (131, "Don", "Bollywood Action Thriller", "Chandra Barot", "Amitabh Bachchan Zeenat Aman Pran", "A simple man from Bombay is recruited by a police officer to pose as a ruthless underworld mafia kingpin.", 1978, 7.7, 30000),
    (132, "Don 2", "Bollywood Action Crime", "Farhan Akhtar", "Shah Rukh Khan Priyanka Chopra Boman Irani", "Don has captured the Asian underworld and now sets his sights on dominating the European mafia.", 2011, 7.0, 85000),
    (133, "Kal Ho Naa Ho", "Bollywood Romance Drama", "Nikkhil Advani", "Shah Rukh Khan Saif Ali Khan Preity Zinta", "A terminally ill man attempts to play matchmaker between his introverted neighbor and her best friend.", 2003, 7.9, 105000),
    (134, "Veer-Zaara", "Bollywood Romance Drama", "Yash Chopra", "Shah Rukh Khan Preity Zinta Rani Mukerji", "An epic love story between an Indian Air Force pilot and a Pakistani woman, spanning decades of sacrifice.", 2004, 7.8, 88000),
    (135, "Devdas", "Bollywood Drama Romance", "Sanjay Leela Bhansali", "Shah Rukh Khan Aishwarya Rai Madhuri Dixit", "A wealthy law graduate descends into severe alcoholism when his family forbids him from marrying his childhood love.", 2002, 7.5, 95000),
    (136, "Kahaani", "Bollywood Mystery Thriller", "Sujoy Ghosh", "Vidya Balan Parambrata Chatterjee Nawazuddin Siddiqui", "A pregnant woman arrives in Kolkata from London to search for her missing husband during the Durga Puja festival.", 2012, 8.1, 72000),
    (137, "Rockstar", "Bollywood Drama Music", "Imtiaz Ali", "Ranbir Kapoor Nargis Fakhri Shammi Kapoor", "A simple college student pursues his dream of becoming a rock star, experiencing heartbreak and self-destruction.", 2011, 7.7, 85000),
    (138, "Jab We Met", "Bollywood Romance Comedy", "Imtiaz Ali", "Shahid Kapoor Kareena Kapoor Tarun Arora", "A depressed wealthy businessman meets a lively, talkative Punjabi girl on a train, changing his life completely.", 2007, 7.9, 90000),
    (139, "Super 30", "Bollywood Biography Drama", "Vikas Bahl", "Hrithik Roshan Mrunal Thakur Aditya Srivastava", "The life of mathematician Anand Kumar, who runs the famous Super 30 program for underprivileged students in Bihar.", 2019, 7.9, 65000),
    (140, "Baby", "Bollywood Action Thriller", "Neeraj Pandey", "Akshay Kumar Rana Daggubati Danny Denzongpa", "An elite counter-terrorism unit races against time to eliminate a major threat to national security.", 2015, 7.9, 58000),

    # Sandalwood Expansion (30 Movies)
    (141, "Gandhada Gudi", "Sandalwood Biography Adventure", "Amoghavarsha", "Puneeth Rajkumar Amoghavarsha", "A breathtaking cinematic journey into the rich biodiversity, forests, and natural wonders of Karnataka with Puneeth Rajkumar.", 2022, 9.1, 60000),
    (142, "Raajakumara", "Sandalwood Action Drama", "Santhosh Ananddram", "Puneeth Rajkumar Priya Anand Anant Nag", "An dutiful adopted son battles corrupt elements to run a home for senior citizens, keeping his father's values alive.", 2017, 8.2, 50000),
    (143, "Sarkari Hi. Pra. Shaale", "Sandalwood Comedy Drama", "Rishab Shetty", "Anant Nag Ranjan Pramod Shetty", "The hilarious and emotional fight of children to save their small Kannada-medium school from being closed.", 2018, 8.3, 40000),
    (144, "Tagaru", "Sandalwood Action Crime", "Duniya Soori", "Shiva Rajkumar Dhananjay Bhavana", "A high-octane police officer clashes with a ruthless underworld gang, told through a brilliant non-linear screenplay.", 2018, 7.8, 38000),
    (145, "Kavaludaari", "Sandalwood Mystery Thriller", "Hemanth M. Rao", "Rishi Anant Nag Achyuth Kumar", "A traffic cop and a retired police inspector team up to solve a cold case involving skeletons found near a road.", 2019, 8.0, 32000),
    (146, "Love Mocktail", "Sandalwood Romance Drama", "Darling Krishna", "Darling Krishna Milana Nagaraj Amrutha Iyengar", "Adi takes a road trip and reminisces about his romantic journey through school, college, and adulthood.", 2020, 8.2, 45000),
    (147, "Love Mocktail 2", "Sandalwood Romance Drama", "Darling Krishna", "Darling Krishna Rachel David Milana Nagaraj", "Adi struggles to cope with the loss of Nidhi, embarking on a path to find peace and fresh companionship.", 2022, 8.0, 38000),
    (148, "Dia", "Sandalwood Romance Drama", "K. S. Ashoka", "Kushee Ravi Pruthvi Ambaar Deekshit Shetty", "A young introverted girl falls in love, but tragic events lead her to believe her lover has passed away.", 2020, 8.2, 42000),
    (149, "Godhi Banna Sadharana Mykattu", "Sandalwood Drama Mystery", "Hemanth M. Rao", "Anant Nag Rakshit Shetty Sruthi Hariharan", "A career-driven man searches for his missing father, who suffers from Alzheimer's, discovering the depth of their relationship.", 2016, 8.6, 35000),
    (150, "Garuda Gamana Vrishabha Vahana", "Sandalwood Crime Drama", "Raj B. Shetty", "Raj B. Shetty Rishab Shetty Gopal Krishna", "A sequence of conflicts arises between two close childhood friends who rise to dominate the Mangalore underworld.", 2021, 8.4, 45000),
    (151, "Bell Bottom", "Sandalwood Comedy Mystery", "Jayatheertha", "Rishab Shetty Hariprriya Achyuth Kumar", "A police constable's son, who grew up reading detective novels, finally gets a chance to solve a major robbery case.", 2019, 8.0, 28000),
    (152, "Avane Srimannarayana", "Sandalwood Comedy Adventure", "Sachin Ravi", "Rakshit Shetty Shanvi Srivastava Balaji Manohar", "A quirky, clever police officer is tasked with retrieving a lost treasure hidden by a bandit clan.", 2019, 7.8, 55000),
    (153, "Kendasampige", "Sandalwood Crime Thriller", "Duniya Soori", "Vikky Varuna Shetty Manvitha Harish", "A young couple goes on the run after being falsely implicated in a major drug trafficking case.", 2015, 8.0, 18000),
    (154, "Jackie", "Sandalwood Action Drama", "Duniya Soori", "Puneeth Rajkumar Bhavana Harshika Poonacha", "A brave youth helps a local priest locate his missing daughter, unearthing a major human trafficking ring.", 2010, 8.2, 30000),
    (155, "Paramathma", "Sandalwood Romance Comedy", "Yogaraj Bhat", "Puneeth Rajkumar Deepa Sannidhi Aindrita Ray", "A whimsical young man pursues a career of wandering and falls in love with an elusive girl.", 2011, 7.8, 28000),
    (156, "Milana", "Sandalwood Romance Drama", "Prakash", "Puneeth Rajkumar Parvathy Thiruvothu Pooja Gandhi", "A married couple in an arranged marriage struggles with past heartbreaks, eventually finding true love.", 2007, 8.4, 35000),
    (157, "Hudugaru", "Sandalwood Drama Action", "K. Madesh", "Puneeth Rajkumar Srinagar Kitty Yogesh Radhika Pandit", "Three best friends sacrifice their personal dreams and safety to help their friend marry his love.", 2011, 7.6, 20000),
    (158, "Anna Bond", "Sandalwood Action Romance", "Duniya Soori", "Puneeth Rajkumar Priyamani Nidhi Subbaiah", "A generous martial arts enthusiast becomes a local vigilante named Anna Bond to stop crime.", 2012, 6.8, 22000),
    (159, "Prithvi", "Sandalwood Drama Thriller", "Jacob Varghese", "Puneeth Rajkumar Parvathy Thiruvothu Srinivasa Murthy", "An honest IAS officer takes on the corrupt mining mafia in Bellary, risking his life for the public interest.", 2010, 8.2, 25000),
    (160, "Babru", "Sandalwood Mystery Adventure", "Sujay Ramaiah", "Sumanth Bhat Mahi VL Sunny Moza", "Two strangers meet on a road trip across the USA, discovering a shared mystery inside their car.", 2019, 7.4, 15000),
    (161, "Shivalinga", "Sandalwood Horror Mystery", "P. Vasu", "Shiva Rajkumar Vedhika Urvashi", "A CID officer investigates a suspicious death on a train, while his wife becomes possessed by a spirit.", 2016, 7.4, 25000),
    (162, "Mufti", "Sandalwood Action Crime", "Narthan", "Shiva Rajkumar Sriimurali Shanvi Srivastava", "An undercover police officer goes deep into the underworld to track down a benevolent but feared don.", 2017, 8.1, 48000),
    (163, "Bhajarangi", "Sandalwood Fantasy Action", "A. Harsha", "Shiva Rajkumar Aindrita Ray Rukmini Vijayakumar", "A young man goes to a village to solve family issues, discovering he is the reincarnation of a local savior.", 2013, 7.8, 30000),
    (164, "Kaddipudi", "Sandalwood Crime Drama", "Duniya Soori", "Shiva Rajkumar Radhika Pandit Rangayana Raghu", "A former henchman wants to renounce his life of crime, but local politicians and rival gangs won't let him leave.", 2013, 8.0, 22000),
    (165, "Jogi", "Sandalwood Drama Action", "Prem", "Shiva Rajkumar Jennifer Kotwal Arundhathi Nag", "A village boy goes to the city to earn money for his mother, but accidentally becomes the most feared underworld don.", 2005, 8.2, 45000),
    (166, "Raja Huli", "Sandalwood Comedy Drama", "Guru Deshpande", "Yash Meghana Raj Charan Raj", "A loyal friend tries to help his college friend win a girl's hand, causing severe village misunderstandings.", 2013, 7.8, 28000),
    (167, "Googly", "Sandalwood Romance Comedy", "Pawan Wadeyar", "Yash Kriti Kharbanda Anant Nag", "Two college students fall in love but separate due to misunderstandings, meeting again at a business summit.", 2013, 7.8, 42000),
    (168, "Santu Straight Forward", "Sandalwood Romance Action", "Mahesh Rao", "Yash Radhika Pandit Shaheen Khan", "A straightforward, fearless youth falls in love with a girl who is already engaged to a dangerous gangster.", 2016, 7.2, 35000),
    (169, "Masterpiece", "Sandalwood Action Thriller", "Manju Mandavya", "Yash Shanvi Srivastava Suhasini Maniratnam", "An ambitious youth wants to become a popular villain, but becomes a hero after saving local citizens.", 2015, 7.2, 30000),
    (170, "Gajakesari", "Sandalwood Adventure Action", "S. Krishna", "Yash Amulya Anant Nag", "An energetic youth goes to an ancient forest to capture an elephant, discovering his historical lineage.", 2014, 7.6, 32000),
]


def create_sample_dataset(force: bool = False) -> pd.DataFrame:
    """Create movies.csv when missing and return it as a DataFrame."""
    DATASET_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DATASET_PATH.exists() and not force:
        return pd.read_csv(DATASET_PATH)

    columns = [
        "item_id",
        "title",
        "category",
        "creator",
        "cast",
        "description",
        "year",
        "rating",
        "popularity",
    ]
    df = pd.DataFrame(SAMPLE_MOVIES, columns=columns)
    df["tags"] = (
        df["category"].fillna("")
        + " "
        + df["creator"].fillna("")
        + " "
        + df["cast"].fillna("")
        + " "
        + df["description"].fillna("")
    )
    df.to_csv(DATASET_PATH, index=False)
    return df
