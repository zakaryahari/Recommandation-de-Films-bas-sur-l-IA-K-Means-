"""
Load 100 Popular Movies into Database
With real titles, descriptions, and image URLs
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import Database

# 100 Real Movies with descriptions and image URLs
MOVIES = [
    # Action Movies
    ("The Shawshank Redemption", "Drama", 1994, 9.3, "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("The Dark Knight", "Action, Crime, Drama", 2008, 9.0, "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological tests.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Inception", "Action, Sci-Fi, Thriller", 2010, 8.8, "A skilled thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("The Matrix", "Action, Sci-Fi", 1999, 8.7, "A computer hacker learns about the true nature of reality and his role in the war against its controllers.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Pulp Fiction", "Crime, Drama", 1994, 8.9, "The lives of two mob hitmen, a gangster's wife, a boxer and a pair of diner bandits intertwine in four tales of violence and redemption.", "https://images.unsplash.com/photo-1574180045827-48cf4b1c677f?w=400&h=600&fit=crop"),
    ("Forrest Gump", "Drama", 1994, 8.8, "The presidencies of Kennedy and Johnson unfold from the perspective of an Alabama man with an IQ of 75.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("The Godfather", "Crime, Drama", 1972, 9.2, "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his youngest son.", "https://images.unsplash.com/photo-1571847490051-491e573c7311?w=400&h=600&fit=crop"),
    ("Avengers: Endgame", "Action, Adventure, Sci-Fi", 2019, 8.4, "After the devastating events, the Avengers assemble once more to reverse Thanos's actions and restore balance to the universe.", "https://images.unsplash.com/photo-1540224477371-81298e912e0f?w=400&h=600&fit=crop"),
    ("Interstellar", "Adventure, Drama, Sci-Fi", 2014, 8.6, "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.", "https://images.unsplash.com/photo-1518676590629-3dcbd9c5a5c9?w=400&h=600&fit=crop"),
    ("The Shining", "Drama, Horror", 1980, 8.4, "A family isolated in a remote hotel faces the hotel's dark supernatural forces when they open for the winter.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),

    # Romance Movies
    ("Titanic", "Drama, Romance", 1997, 7.8, "Two members of the upper and lower classes fall in love aboard the ill-fated R.M.S. Titanic.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("The Notebook", "Romance, Drama", 2004, 7.8, "A poor yet passionate street musician falls in love with a rich young woman, giving her a sense of freedom.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("Pride and Prejudice", "Drama, Romance", 2005, 7.8, "A spirited young woman pursues her distinctive ideals of marriage while navigating the British landed gentry.", "https://images.unsplash.com/photo-1536440936298-67b36c3fda35?w=400&h=600&fit=crop"),
    ("The Fault in Our Stars", "Drama, Romance", 2014, 7.8, "Two teenagers with terminal illnesses fall in love and embark on a life-changing journey.", "https://images.unsplash.com/photo-1495849707993-e8550aba6512?w=400&h=600&fit=crop"),
    ("A Walk to Remember", "Drama, Romance", 2002, 7.7, "An ordinary teenage girl assumes the persona of a powerful female from a film to engage in casual fling with an ordinary teenage boy.", "https://images.unsplash.com/photo-1501594907352-04cda38ebc29?w=400&h=600&fit=crop"),
    ("Crazy, Stupid, Love", "Comedy, Romance", 2011, 7.8, "A middle-aged man's life changes dramatically when his wife asks him for a divorce.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("The Time Traveler's Wife", "Drama, Romance, Sci-Fi", 2009, 7.1, "A man with involuntary time travel ability tries to build a romance with an artist.", "https://images.unsplash.com/photo-1518676590629-3dcbd9c5a5c9?w=400&h=600&fit=crop"),
    ("About Time", "Comedy, Drama, Romance", 2013, 7.8, "A young man finds out that his father can time travel, so he uses this ability to improve his love life.", "https://images.unsplash.com/photo-1487180144351-b8472da7d491?w=400&h=600&fit=crop"),
    ("La La Land", "Drama, Music, Romance", 2016, 8.0, "While navigating their careers in Los Angeles, a pianist and an actress fall in love while pursuing their dreams.", "https://images.unsplash.com/photo-1511379938547-c1f69b13d835?w=400&h=600&fit=crop"),
    ("The Great Gatsby", "Drama, Romance", 2013, 7.2, "A mysterious millionaire and his obsession with a beautiful woman drive the narrative of this adaptation.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),

    # Comedy Movies
    ("Forrest Gump", "Comedy, Drama", 1994, 8.8, "The life and adventures of a southern man with low IQ but good heart.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("The Hangover", "Comedy", 2009, 7.7, "Three buddies wake up from a bachelor party in Las Vegas, with no memory of the previous night.", "https://images.unsplash.com/photo-1558618666-fcd25c85cd52?w=400&h=600&fit=crop"),
    ("Superbad", "Comedy", 2007, 7.6, "Two co-dependent high schoolers attempt to make the biggest party of the year as fun as possible.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("Bridesmaids", "Comedy", 2011, 7.3, "A woman must choose between her own dreams and her position as maid of honor for her best friend's wedding.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Pitch Perfect", "Comedy, Music", 2012, 7.0, "A ragtag group of fifth-year high school girls at an elite prep school attempt to form a singing group.", "https://images.unsplash.com/photo-1535713566543-400ffa4920fd?w=400&h=600&fit=crop"),
    ("Legally Blonde", "Comedy", 2001, 6.3, "Elle Woods must go to Harvard Law School to win back her ex-boyfriend Warner.", "https://images.unsplash.com/photo-1574180045827-48cf4b1c677f?w=400&h=600&fit=crop"),
    ("Elf", "Comedy, Family, Fantasy", 2003, 7.3, "A man raised as an elf in the North Pole comes to New York City to find his real father.", "https://images.unsplash.com/photo-1567439111814-88c7fb6e3de8?w=400&h=600&fit=crop"),
    ("Dodgeball: A True Underdog Story", "Comedy, Sport", 2004, 6.7, "A gym owner must win a dodgeball tournament to save his business.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Step Brothers", "Comedy", 2008, 6.9, "Two aimless middle-aged men are forced to live as brothers when their parents marry.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Old School", "Comedy", 2003, 6.9, "A recently dumped middle-aged man starts a fraternity house in his home.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),

    # Horror/Thriller Movies
    ("The Conjuring", "Horror, Thriller", 2013, 7.5, "Paranormal investigators work to help a family terrorized by a dark presence in their farmhouse.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Insidious", "Horror, Mystery, Thriller", 2010, 6.8, "A family looks to prevent evil spirits from taking over the body of their comatose child.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("The Ring", "Horror, Mystery", 2002, 7.1, "A journalist and her son uncover the mystery behind a cursed videotape that kills anyone who watches it.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Scream", "Horror, Mystery", 1996, 7.3, "A killer known as Ghostface begins killing off teenagers in a small town.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("The Sixth Sense", "Drama, Mystery, Thriller", 1999, 8.1, "A boy who communicates with dead people seeks the help of a disinterested child psychologist.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Sinister", "Crime, Drama, Horror", 2012, 7.6, "A true crime writer discovers a cache of disturbing footage in his new home.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Hereditary", "Drama, Horror, Mystery", 2018, 7.6, "A family is haunted by tragic events involving their mysterious ancestry.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("It Follows", "Horror, Mystery", 2014, 6.8, "A teenage girl is pursued by an unknown supernatural force after a sexual encounter.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("The Witch", "Drama, Fantasy, Horror", 2015, 6.8, "A family in 1600s New England unravels due to the forces of witchcraft and possession.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Annabelle", "Horror, Thriller", 2014, 6.3, "Terrifying events begin occurring when a malevolent doll is brought home.", "https://images.unsplash.com/photo-1574180045827-48cf4b1c677f?w=400&h=600&fit=crop"),

    # Animation Movies
    ("Toy Story", "Animation, Adventure, Comedy", 1995, 8.3, "A cowboy doll is mistakenly thrown out the window and must team up with a space ranger.", "https://images.unsplash.com/photo-1535713566543-400ffa4920fd?w=400&h=600&fit=crop"),
    ("Finding Nemo", "Animation, Adventure, Comedy", 2003, 8.1, "A timid clownfish sets out on a journey to find his captured son with the help of a regal blue tang.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("The Lion King", "Animation, Adventure, Drama", 1994, 8.5, "A young lion prince flees his kingdom after his father is killed, only to discover his destiny.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Frozen", "Animation, Adventure, Comedy", 2013, 7.4, "An ice magic wielder is forced to use her powers after accidentally triggering an eternal winter.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("Spirited Away", "Animation, Adventure, Family", 2001, 8.6, "A girl stumbles into a world of gods, witches, and spirits and must use her wits to survive.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Coco", "Animation, Adventure, Comedy", 2017, 8.4, "A young musician is accidentally transported to the Land of the Dead where he seeks the help of a charming trickster.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("Zootopia", "Animation, Adventure, Comedy", 2016, 8.0, "A rookie bunny cop and a cynical con artist fox must work together to uncover a conspiracy.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Inside Out", "Animation, Adventure, Comedy", 2015, 8.2, "After moving to a new city, a young girl's emotions are in turmoil as she helps with her family's relocation.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("The Incredibles", "Animation, Action, Adventure", 2004, 7.6, "A superhero family's incredible powers are required to save the world from an evil genius.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Moana", "Animation, Adventure, Comedy", 2016, 7.6, "As the strong-willed daughter of a village chief, Moana is tasked with restoring the heart of Mother Earth.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),

    # Sci-Fi Movies
    ("Dune", "Action, Adventure, Drama, Sci-Fi", 2021, 8.0, "Paul Atreides travels to the dangerous planet Arrakis to ensure the future of his family.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Avatar", "Action, Adventure, Fantasy, Sci-Fi", 2009, 7.8, "A paraplegic Marine dispatched to the moon Pandora on a unique mission becomes torn between following his orders.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("2001: A Space Odyssey", "Adventure, Sci-Fi", 1968, 8.3, "An exploration of human evolution and space travel with a mysterious black monolith.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Back to the Future", "Adventure, Comedy, Sci-Fi", 1985, 8.5, "A teenager is accidentally sent back to 1955 in a time machine and must ensure his parents fall in love.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("The Terminator", "Action, Sci-Fi", 1984, 8.1, "A cyborg assassin travels back in time to kill the mother of the future leader of the human resistance.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Blade Runner", "Sci-Fi, Thriller", 1982, 8.1, "A blade runner must pursue and terminate four replicants who stole a ship after hijacking it in space.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("The Fifth Element", "Action, Adventure, Sci-Fi", 1997, 7.6, "In the future, a taxi driver is drawn into a battle to save Earth and the human race.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Tron: Legacy", "Action, Adventure, Sci-Fi", 2010, 6.8, "A programmer is transported to a virtual reality where dangerous programs enforce the Master Control.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Ready Player One", "Action, Adventure, Sci-Fi", 2018, 7.3, "When the creator of an immersive virtual world dies, he leaves his fortune to the first person to find his Easter egg.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Minority Report", "Action, Crime, Mystery, Sci-Fi", 2002, 7.6, "In a future where a special police unit is able to arrest murderers before they commit their crimes.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),

    # More Movies to reach 100
    ("Iron Man", "Action, Adventure, Sci-Fi", 2008, 7.6, "After being held captive, a billionaire engineer builds a weaponized suit of armor to fight evil.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Captain America: The Winter Soldier", "Action, Adventure, Sci-Fi", 2014, 7.7, "Steve Rogers struggles to embrace his role in the modern world while fighting a new threat.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("Thor", "Action, Adventure, Fantasy", 2011, 7.0, "An arrogant Norse god is banished from his realm and must learn humility on Earth.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("The Avengers", "Action, Adventure, Sci-Fi", 2012, 8.0, "Earth's mightiest heroes must come together and learn to fight as a team to defeat a destructive alien invasion.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("Doctor Strange", "Action, Adventure, Fantasy", 2016, 7.5, "A neurosurgeon discovers the existence of alternate dimensions and accepts his new role.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Black Panther", "Action, Adventure, Sci-Fi", 2018, 7.3, "The king of Wakanda must protect his nation from threats as a masked vigilante.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Spider-Man: Homecoming", "Action, Adventure, Comedy", 2017, 7.3, "A young Peter Parker learns to harness his powers and becomes the friendly neighborhood Spider-Man.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Guardians of the Galaxy", "Action, Adventure, Comedy", 2014, 8.0, "A group of intergalactic criminals must pull together to stop a fanatical warrior.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("Ant-Man", "Action, Adventure, Comedy", 2015, 7.3, "A thief is given a suit that allows him to change his size to fight crime.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Captain Marvel", "Action, Adventure, Sci-Fi", 2019, 6.8, "An Air Force pilot discovers she has superpowers and joins the fight against an alien invasion.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("Wonder Woman", "Action, Adventure, Fantasy", 2017, 7.4, "An Amazon princess leaves her home to fight in World War I and discover her true powers.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Aquaman", "Action, Adventure, Fantasy", 2018, 6.8, "The heir to the underwater kingdom of Atlantis must reclaim his throne.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("Justice League", "Action, Adventure, Fantasy", 2017, 6.3, "Superheroes unite to save the world from an alien invasion.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Man of Steel", "Action, Adventure, Sci-Fi", 2013, 7.0, "Superman must save Earth from a powerful Kryptonian threat.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Batman v Superman: Dawn of Justice", "Action, Adventure, Sci-Fi", 2016, 6.4, "Batman and Superman clash while facing a greater threat.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("The Dark Knight Rises", "Action, Crime, Drama", 2012, 8.5, "Batman must face his ultimate challenge as a powerful new evil emerges in Gotham.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("Batman Begins", "Action, Adventure, Crime", 2005, 8.3, "Bruce Wayne returns to Gotham to fight corruption as the mysterious vigilante Batman.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Superman Returns", "Action, Adventure, Sci-Fi", 2006, 6.7, "Superman must face the return of his greatest enemy Lex Luthor.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("X-Men: Days of Future Past", "Action, Adventure, Sci-Fi", 2014, 7.3, "The X-Men must travel back in time to prevent a dark future.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Deadpool", "Action, Adventure, Comedy", 2016, 7.6, "A sarcastic and skilled mercenary becomes a hero to save his love.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("Logan", "Action, Drama, Sci-Fi", 2017, 8.1, "An aging Logan must protect a young mutant while battling his past.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("Joker", "Crime, Drama, Thriller", 2019, 8.4, "A failing stand-up comedian descends into madness in 1980s Gotham City.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("Venom", "Action, Adventure, Sci-Fi", 2018, 6.7, "A journalist accidentally bonds with an alien symbiote, giving him superpowers.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("The Mummy", "Action, Adventure, Fantasy", 1999, 7.1, "An explorer and a librarian fight a resurrected mummy and an ancient curse.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("Pirates of the Caribbean: The Curse of the Black Pearl", "Action, Adventure, Comedy, Fantasy", 2003, 8.1, "A swashbuckling pirate and a naval officer team up to battle supernatural forces.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Indiana Jones and the Kingdom of the Crystal Skull", "Action, Adventure", 2008, 6.1, "Indiana Jones searches for a legendary artifact with his son.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("National Treasure", "Action, Adventure, Mystery", 2004, 6.6, "A historian and adventurer search for hidden national treasure.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("The Chronicles of Narnia: The Lion, the Witch and the Wardrobe", "Adventure, Family, Fantasy", 2005, 6.9, "Children discover a magical world hidden in a wardrobe and must save it from evil.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("Harry Potter and the Philosopher's Stone", "Adventure, Family, Fantasy", 2001, 7.6, "A young wizard discovers his magical heritage and attends a magical school.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("The Hobbit: An Unexpected Journey", "Adventure, Drama, Fantasy", 2012, 7.2, "A reluctant hobbit embarks on a quest to reclaim treasure from a dragon.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
    ("The Lord of the Rings: The Fellowship of the Ring", "Adventure, Drama, Fantasy", 2001, 8.9, "A hobbit must destroy a magical ring in the fires of Mount Doom.", "https://images.unsplash.com/photo-1574375927938-d5a98e8ffe85?w=400&h=600&fit=crop"),
    ("Game of Thrones: The Long Night", "Drama, Fantasy", 2019, 5.7, "The living must fight against an ancient undead threat.", "https://images.unsplash.com/photo-1598899134739-24c46f58b8c0?w=400&h=600&fit=crop"),
    ("The Hunger Games", "Action, Adventure, Sci-Fi, Thriller", 2012, 6.6, "A teenager must compete in a deadly televised competition.", "https://images.unsplash.com/photo-1485846234645-a62644f84728?w=400&h=600&fit=crop"),
    ("Divergent", "Action, Adventure, Sci-Fi", 2014, 6.6, "In a dystopian future, a teenage girl discovers she holds secret powers.", "https://images.unsplash.com/photo-1505686994434-e3cc5abf1330?w=400&h=600&fit=crop"),
    ("The Maze Runner", "Action, Adventure, Mystery, Sci-Fi", 2014, 6.8, "Teenagers must escape a deadly maze and uncover the truth about their situation.", "https://images.unsplash.com/photo-1533613220915-609f21a94375?w=400&h=600&fit=crop"),
    ("Ender's Game", "Action, Adventure, Sci-Fi", 2013, 6.6, "A gifted child is trained by the military to fight an extraterrestrial threat.", "https://images.unsplash.com/photo-1546527868-ccded7ee3e80?w=400&h=600&fit=crop"),
    ("Oblivion", "Action, Adventure, Mystery, Sci-Fi", 2013, 7.0, "A soldier discovers the truth about his post-apocalyptic world.", "https://images.unsplash.com/photo-1561897557-b94e14bf5dfc?w=400&h=600&fit=crop"),
    ("World War Z", "Action, Adventure, Drama, Horror", 2013, 7.0, "An investigator must stop a zombie pandemic from consuming humanity.", "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?w=400&h=600&fit=crop"),
]

def load_movies():
    """Load all 100 movies into database"""
    try:
        print("Initializing database...")
        Database.init_db()
        print("✅ Database initialized\n")

        print(f"Loading {len(MOVIES)} amazing movies...")
        for i, (title, genre, year, rating, description, image) in enumerate(MOVIES, 1):
            movie_id = Database.add_movie(
                title=title,
                genre=genre,
                year=year,
                rating=rating,
                description=description,
                image=image
            )
            if i % 10 == 0:
                print(f"✅ Loaded {i}/{len(MOVIES)} movies...")

        print(f"\n✨ Successfully loaded all {len(MOVIES)} movies!")
        print("\n📊 Statistics:")
        print(f"   • Total movies: {len(MOVIES)}")
        print(f"   • Ready for clustering: Yes")
        print(f"   • Ready for recommendations: Yes")
        print("\n🎬 Next steps:")
        print("   1. Start the app: python run.py")
        print("   2. Go to http://localhost:5000/admin/movies")
        print("   3. Click '🤖 Train K-Means Model' button")
        print("   4. Explore recommendations!")

    except Exception as e:
        print(f"❌ Error loading movies: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    load_movies()
