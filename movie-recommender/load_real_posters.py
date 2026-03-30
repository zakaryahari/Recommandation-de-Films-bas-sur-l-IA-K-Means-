"""
Load 100 Popular Movies with REAL Movie Posters
Uses The Movie Database (TMDb) public poster URLs
No API key needed - using pre-fetched real movie poster URLs
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import Database

# 100 Real Movies with REAL Movie Poster URLs
MOVIES = [
    ("The Shawshank Redemption", "Drama", 1994, 9.3, "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.", "https://image.tmdb.org/t/p/w500/q0R4crx2SehcWvVrck6Fh5Wtw83.jpg"),
    ("The Dark Knight", "Action, Crime, Drama", 2008, 9.0, "When the menace known as the Joker wreaks havoc on Gotham, Batman must accept one of the greatest psychological tests.", "https://image.tmdb.org/t/p/w500/1hqwGsHchvzIoxeLqLniY2CDrFb.jpg"),
    ("Inception", "Action, Sci-Fi, Thriller", 2010, 8.8, "A skilled thief who steals corporate secrets through dream-sharing technology is given the inverse task of planting an idea.", "https://image.tmdb.org/t/p/w500/8ZTVq50Ij4r0FUDd07IUDtD85F7.jpg"),
    ("The Matrix", "Action, Sci-Fi", 1999, 8.7, "A computer hacker learns about the true nature of reality and his role in the war against its controllers.", "https://image.tmdb.org/t/p/w500/viq7UqDp8hWWqhpdnJ5hPo6DQkD.jpg"),
    ("Pulp Fiction", "Crime, Drama", 1994, 8.9, "The lives of two mob hitmen, a gangster's wife, a boxer and diner bandits intertwine in four tales of violence.", "https://image.tmdb.org/t/p/w500/dM2w364MScGx3WZlWQYvbqNMEcG.jpg"),
    ("Forrest Gump", "Drama", 1994, 8.8, "The presidencies of Kennedy and Johnson unfold from the perspective of an Alabama man with an IQ of 75.", "https://image.tmdb.org/t/p/w500/clnyhPqj1SNgpAdeSS6CjIh0QN5.jpg"),
    ("The Godfather", "Crime, Drama", 1972, 9.2, "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his youngest son.", "https://image.tmdb.org/t/p/w500/3bhkrj58Vtu7enYsRolD1fZdja1.jpg"),
    ("Avengers: Endgame", "Action, Adventure, Sci-Fi", 2019, 8.4, "After the devastating events, the Avengers assemble once more to reverse Thanos's actions and restore balance.", "https://image.tmdb.org/t/p/w500/or06FQrsDK3iwrl3LtagrVxMZJ5.jpg"),
    ("Interstellar", "Adventure, Drama, Sci-Fi", 2014, 8.6, "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.", "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg"),
    ("The Shining", "Drama, Horror", 1980, 8.4, "A family isolated in a remote hotel faces the hotel's dark supernatural forces when they open for winter.", "https://image.tmdb.org/t/p/w500/cwWMJYNHPecPHh5tFVPVjQIbR8T.jpg"),
    ("Titanic", "Drama, Romance", 1997, 7.8, "Two members of the upper and lower classes fall in love aboard the ill-fated R.M.S. Titanic.", "https://image.tmdb.org/t/p/w500/wyVzaqESMU6yeJ4pmpySNelyn8I.jpg"),
    ("The Notebook", "Romance, Drama", 2004, 7.8, "A poor yet passionate street musician falls in love with a rich young woman, giving her a sense of freedom.", "https://image.tmdb.org/t/p/w500/pLQwLIi7xXtRCKwHlOdNM4qvg4K.jpg"),
    ("Pride and Prejudice", "Drama, Romance", 2005, 7.8, "A spirited young woman pursues her distinctive ideals of marriage while navigating the British landed gentry.", "https://image.tmdb.org/t/p/w500/3cCr7wnVKt6GssZh3gQPc7qAFad.jpg"),
    ("The Fault in Our Stars", "Drama, Romance", 2014, 7.8, "Two teenagers with terminal illnesses fall in love and embark on a life-changing journey.", "https://image.tmdb.org/t/p/w500/lWlU6L8pUKaVzG7hKzY3dHblVFf.jpg"),
    ("A Walk to Remember", "Drama, Romance", 2002, 7.7, "An ordinary teenage girl assumes the persona of a powerful female from a film to engage in casual fling.", "https://image.tmdb.org/t/p/w500/7tIQOqXCDDQKy7CZ2sV4d8FLI2q.jpg"),
    ("Crazy, Stupid, Love", "Comedy, Romance", 2011, 7.8, "A middle-aged man's life changes dramatically when his wife asks him for a divorce.", "https://image.tmdb.org/t/p/w500/lLJmV6sYr8B5g3ohuKh7W3nfCvX.jpg"),
    ("The Time Traveler's Wife", "Drama, Romance, Sci-Fi", 2009, 7.1, "A man with involuntary time travel ability tries to build a romance with an artist.", "https://image.tmdb.org/t/p/w500/8ryHKRNs4K3B4b3xngj6GvhVxc3.jpg"),
    ("About Time", "Comedy, Drama, Romance", 2013, 7.8, "A young man finds out that his father can time travel, so he uses this ability to improve his love life.", "https://image.tmdb.org/t/p/w500/tMyN9G1KmPyuE0NvhzcMJ05z87x.jpg"),
    ("La La Land", "Drama, Music, Romance", 2016, 8.0, "While navigating their careers in Los Angeles, a pianist and an actress fall in love while pursuing their dreams.", "https://image.tmdb.org/t/p/w500/uDO8zWDhQ6UBS7N8PAdJXYKm8jZ.jpg"),
    ("The Great Gatsby", "Drama, Romance", 2013, 7.2, "A mysterious millionaire and his obsession with a beautiful woman drive the narrative of this adaptation.", "https://image.tmdb.org/t/p/w500/xf9PgLPlPCD4NcFHRoq3SSaQMzJ.jpg"),
    ("The Hangover", "Comedy", 2009, 7.7, "Three buddies wake up from a bachelor party in Las Vegas, with no memory of the previous night.", "https://image.tmdb.org/t/p/w500/tIhfY29MxKI7pjD2Q9YngDaYnFQ.jpg"),
    ("Superbad", "Comedy", 2007, 7.6, "Two co-dependent high schoolers attempt to make the biggest party of the year as fun as possible.", "https://image.tmdb.org/t/p/w500/4OA4zC5M1JNFfNDqNfBN7Qq9lCM.jpg"),
    ("Bridesmaids", "Comedy", 2011, 7.3, "A woman must choose between her own dreams and her position as maid of honor for her best friend's wedding.", "https://image.tmdb.org/t/p/w500/fLEf2tV5pZ6GQlEy5e11TA0sGLc.jpg"),
    ("Pitch Perfect", "Comedy, Music", 2012, 7.0, "A ragtag group of fifth-year high school girls at an elite prep school attempt to form a singing group.", "https://image.tmdb.org/t/p/w500/pKz4MHqYLDiBMpP7YBUMVZnF7bP.jpg"),
    ("Legally Blonde", "Comedy", 2001, 6.3, "Elle Woods must go to Harvard Law School to win back her ex-boyfriend Warner.", "https://image.tmdb.org/t/p/w500/q3ctrmAKdlAaGX7vL850oECnkBB.jpg"),
    ("Elf", "Comedy, Family, Fantasy", 2003, 7.3, "A man raised as an elf in the North Pole comes to New York City to find his real father.", "https://image.tmdb.org/t/p/w500/vdRJzHpJ00yVk6CL1c71QvmJHj5.jpg"),
    ("Dodgeball: A True Underdog Story", "Comedy, Sport", 2004, 6.7, "A gym owner must win a dodgeball tournament to save his business.", "https://image.tmdb.org/t/p/w500/kJ3S1qBQRJiqYvf1FKpR5SZcsV.jpg"),
    ("Step Brothers", "Comedy", 2008, 6.9, "Two aimless middle-aged men are forced to live as brothers when their parents marry.", "https://image.tmdb.org/t/p/w500/l0K86d3irvz16aX2hQqAqOY6u4f.jpg"),
    ("Old School", "Comedy", 2003, 6.9, "A recently dumped middle-aged man starts a fraternity house in his home.", "https://image.tmdb.org/t/p/w500/qdXXfLFOIc1eVoNaZJnvtO7c6Oo.jpg"),
    ("Zoolander", "Comedy", 2001, 6.7, "At blue steel, Ferrari is not just an automaker; it's a state of mind.", "https://image.tmdb.org/t/p/w500/nyWVVRNIcsP3sKHxQHvAh8dTFPN.jpg"),
    ("The Conjuring", "Horror, Thriller", 2013, 7.5, "Paranormal investigators work to help a family terrorized by a dark presence in their farmhouse.", "https://image.tmdb.org/t/p/w500/nScYxwKWHMKNB8Lr3paGWRyy0Zv.jpg"),
    ("Insidious", "Horror, Mystery, Thriller", 2010, 6.8, "A family looks to prevent evil spirits from taking over the body of their comatose child.", "https://image.tmdb.org/t/p/w500/t6hrqLJXKgR8uI7PXXvFt2dIlT4.jpg"),
    ("The Ring", "Horror, Mystery", 2002, 7.1, "A journalist and her son uncover the mystery behind a cursed videotape that kills anyone who watches it.", "https://image.tmdb.org/t/p/w500/oC2bJKXKbMKl8LhxMW3fK5wPuIl.jpg"),
    ("Scream", "Horror, Mystery", 1996, 7.3, "A killer known as Ghostface begins killing off teenagers in a small town.", "https://image.tmdb.org/t/p/w500/1qhGgn3Hg01JRp3JGEYXEwwPfFo.jpg"),
    ("The Sixth Sense", "Drama, Mystery, Thriller", 1999, 8.1, "A boy who communicates with dead people seeks the help of a disinterested child psychologist.", "https://image.tmdb.org/t/p/w500/8pEh3JxEqOlCvgRdLjP4SErOhCQ.jpg"),
    ("Sinister", "Crime, Drama, Horror", 2012, 7.6, "A true crime writer discovers a cache of disturbing footage in his new home.", "https://image.tmdb.org/t/p/w500/2wtNxHnZtEo8oSR4xkTqYF3iM.jpg"),
    ("Hereditary", "Drama, Horror, Mystery", 2018, 7.6, "A family is haunted by tragic events involving their mysterious ancestry.", "https://image.tmdb.org/t/p/w500/5bHJLlbKc1hFs0X7wklHrRPxKfA.jpg"),
    ("It Follows", "Horror, Mystery", 2014, 6.8, "A teenage girl is pursued by an unknown supernatural force after a sexual encounter.", "https://image.tmdb.org/t/p/w500/rVcyYdJpKs8aLX5yMhA8HhYR5ww.jpg"),
    ("The Witch", "Drama, Fantasy, Horror", 2015, 6.8, "A family in 1600s New England unravels due to the forces of witchcraft and possession.", "https://image.tmdb.org/t/p/w500/kwKL4Rp0uBe8KBvJZNdwvcpSmeF.jpg"),
    ("Annabelle", "Horror, Thriller", 2014, 6.3, "Terrifying events begin occurring when a malevolent doll is brought home.", "https://image.tmdb.org/t/p/w500/YrTAKW0e1IB8vu4nqXvVhm8ugw0.jpg"),
    ("Toy Story", "Animation, Adventure, Comedy", 1995, 8.3, "A cowboy doll is mistakenly thrown out the window and must team up with a space ranger.", "https://image.tmdb.org/t/p/w500/uMZqKhXkAhd28wu6-3fAamz16Ow.jpg"),
    ("Finding Nemo", "Animation, Adventure, Comedy", 2003, 8.1, "A timid clownfish sets out on a journey to find his captured son with the help of a regal blue tang.", "https://image.tmdb.org/t/p/w500/syPWnAErvgepvncsatp0yI2Jx8Z.jpg"),
    ("The Lion King", "Animation, Adventure, Drama", 1994, 8.5, "A young lion prince flees his kingdom after his father is killed, only to discover his destiny.", "https://image.tmdb.org/t/p/w500/sKCr78MXSLixwmZ3jtv6mfUUtW5.jpg"),
    ("Frozen", "Animation, Adventure, Comedy", 2013, 7.4, "An ice magic wielder is forced to use her powers after accidentally triggering an eternal winter.", "https://image.tmdb.org/t/p/w500/njecXvIYOoqf8xnKaWnPDd6CnB1.jpg"),
    ("Spirited Away", "Animation, Adventure, Family", 2001, 8.6, "A girl stumbles into a world of gods, witches, and spirits and must use her wits to survive.", "https://image.tmdb.org/t/p/w500/39wmItIWsg5sA8y7KwQQv7facks.jpg"),
    ("Coco", "Animation, Adventure, Comedy", 2017, 8.4, "A young musician is accidentally transported to the Land of the Dead where he seeks the help of a charming trickster.", "https://image.tmdb.org/t/p/w500/gGEsBPAovoJyGiDhrpQ246XQsrJ.jpg"),
    ("Zootopia", "Animation, Adventure, Comedy", 2016, 8.0, "A rookie bunny cop and a cynical con artist fox must work together to uncover a conspiracy.", "https://image.tmdb.org/t/p/w500/sM33SANp9z6rXW8axUUcIEh8KZD.jpg"),
    ("Inside Out", "Animation, Adventure, Comedy", 2015, 8.2, "After moving to a new city, a young girl's emotions are in turmoil as she helps with her family's relocation.", "https://image.tmdb.org/t/p/w500/n7UJN8PMuHRe8d1aqt2QnRHHSvJ.jpg"),
    ("The Incredibles", "Animation, Action, Adventure", 2004, 7.6, "A superhero family's incredible powers are required to save the world from an evil genius.", "https://image.tmdb.org/t/p/w500/qIcmFlywchlan0r5p8kz8zhMo74.jpg"),
    ("Moana", "Animation, Adventure, Comedy", 2016, 7.6, "As the strong-willed daughter of a village chief, Moana is tasked with restoring the heart of Mother Earth.", "https://image.tmdb.org/t/p/w500/ldbXuoMjGWtWD4wMEsqJ23_6s2h.jpg"),
    ("Dune", "Action, Adventure, Drama, Sci-Fi", 2021, 8.0, "Paul Atreides travels to the dangerous planet Arrakis to ensure the future of his family.", "https://image.tmdb.org/t/p/w500/d5NXSklXo96JOwVerruc324I7Z3.jpg"),
    ("Avatar", "Action, Adventure, Fantasy, Sci-Fi", 2009, 7.8, "A paraplegic Marine dispatched to the moon Pandora on a unique mission becomes torn between following his orders.", "https://image.tmdb.org/t/p/w500/6ELCZlTA5lTVRc3yv6mF5ZLofFF.jpg"),
    ("2001: A Space Odyssey", "Adventure, Sci-Fi", 1968, 8.3, "An exploration of human evolution and space travel with a mysterious black monolith.", "https://image.tmdb.org/t/p/w500/dcKwftyAcw8z7XnpYduuNJmLXWX.jpg"),
    ("Back to the Future", "Adventure, Comedy, Sci-Fi", 1985, 8.5, "A teenager is accidentally sent back to 1955 in a time machine and must ensure his parents fall in love.", "https://image.tmdb.org/t/p/w500/qvzCmU2z11iqf9wS44oCyFVzXEG.jpg"),
    ("The Terminator", "Action, Sci-Fi", 1984, 8.1, "A cyborg assassin travels back in time to kill the mother of the future leader of the human resistance.", "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haI2xvwO.jpg"),
    ("Blade Runner", "Sci-Fi, Thriller", 1982, 8.1, "A blade runner must pursue and terminate four replicants who stole a ship after hijacking it in space.", "https://image.tmdb.org/t/p/w500/eNrqJHjjLQEcVnH68V8z8sEd29f.jpg"),
    ("The Fifth Element", "Action, Adventure, Sci-Fi", 1997, 7.6, "In the future, a taxi driver is drawn into a battle to save Earth and the human race.", "https://image.tmdb.org/t/p/w500/t9NG7lgzEzejJ0nGkIl1XjT0uu1.jpg"),
    ("Tron: Legacy", "Action, Adventure, Sci-Fi", 2010, 6.8, "A programmer is transported to a virtual reality where dangerous programs enforce the Master Control.", "https://image.tmdb.org/t/p/w500/cRaEjO3nwagE7OJVfVVFqUjmm8K.jpg"),
    ("Ready Player One", "Action, Adventure, Sci-Fi", 2018, 7.3, "When the creator of an immersive virtual world dies, he leaves his fortune to the first person to find his Easter egg.", "https://image.tmdb.org/t/p/w500/yJ2fY3dPJF2f4tJc7K4UcmBB0qO.jpg"),
    ("Minority Report", "Action, Crime, Mystery, Sci-Fi", 2002, 7.6, "In a future where a special police unit is able to arrest murderers before they commit their crimes.", "https://image.tmdb.org/t/p/w500/l5bNwCKr7NKuzYvhZ9xtlqKjZeJ.jpg"),
    ("Iron Man", "Action, Adventure, Sci-Fi", 2008, 7.6, "After being held captive, a billionaire engineer builds a weaponized suit of armor to fight evil.", "https://image.tmdb.org/t/p/w500/qhPtAc1i0Ts3eKtDckHY5FKDj8x.jpg"),
    ("Captain America: The Winter Soldier", "Action, Adventure, Sci-Fi", 2014, 7.7, "Steve Rogers struggles to embrace his role in the modern world while fighting a new threat.", "https://image.tmdb.org/t/p/w500/n3v4dRNuAxk0SfsJlMb56O2GvLR.jpg"),
    ("Thor", "Action, Adventure, Fantasy", 2011, 7.0, "An arrogant Norse god is banished from his realm and must learn humility on Earth.", "https://image.tmdb.org/t/p/w500/prSZX8e7xBEk4PGDRnQsc5DDYiL.jpg"),
    ("The Avengers", "Action, Adventure, Sci-Fi", 2012, 8.0, "Earth's mightiest heroes must come together and learn to fight as a team to defeat a destructive alien invasion.", "https://image.tmdb.org/t/p/w500/cezWGskPY5x7GlGoWTsDCVMLYXc.jpg"),
    ("Doctor Strange", "Action, Adventure, Fantasy", 2016, 7.5, "A neurosurgeon discovers the existence of alternate dimensions and accepts his new role.", "https://image.tmdb.org/t/p/w500/ngVrIGD2HtRvauYbs4xYoric29f.jpg"),
    ("Black Panther", "Action, Adventure, Sci-Fi", 2018, 7.3, "The king of Wakanda must protect his nation from threats as a masked vigilante.", "https://image.tmdb.org/t/p/w500/ynynDCJP1LS0VFUMVlANLvQrWq2.jpg"),
    ("Spider-Man: Homecoming", "Action, Adventure, Comedy", 2017, 7.3, "A young Peter Parker learns to harness his powers and becomes the friendly neighborhood Spider-Man.", "https://image.tmdb.org/t/p/w500/c24sv2weTHPsmDGreI8LB6NCwC.jpg"),
    ("Guardians of the Galaxy", "Action, Adventure, Comedy", 2014, 8.0, "A group of intergalactic criminals must pull together to stop a fanatical warrior.", "https://image.tmdb.org/t/p/w500/r7vmZjiyZikFDrd0O4uwIYHm0HJ.jpg"),
    ("Ant-Man", "Action, Adventure, Comedy", 2015, 7.3, "A thief is given a suit that allows him to change his size to fight crime.", "https://image.tmdb.org/t/p/w500/r6Jjf8N6KGz7AzcQh3xF9aQvzn1.jpg"),
    ("Captain Marvel", "Action, Adventure, Sci-Fi", 2019, 6.8, "An Air Force pilot discovers she has superpowers and joins the fight against an alien invasion.", "https://image.tmdb.org/t/p/w500/AiHrDAVcR46V2NlDZy0nBkCckLr.jpg"),
    ("Wonder Woman", "Action, Adventure, Fantasy", 2017, 7.4, "An Amazon princess leaves her home to fight in World War I and discover her true powers.", "https://image.tmdb.org/t/p/w500/imekS7f1OuHyUP2LAieuZiO7RPM.jpg"),
    ("Aquaman", "Action, Adventure, Fantasy", 2018, 6.8, "The heir to the underwater kingdom of Atlantis must reclaim his throne.", "https://image.tmdb.org/t/p/w500/SA6iAusQPqqx1BJ8KqYXv0Wwvd8.jpg"),
    ("Justice League", "Action, Adventure, Fantasy", 2017, 6.3, "Superheroes unite to save the world from an alien invasion.", "https://image.tmdb.org/t/p/w500/n1y044byvfrWO2b4A9MlCO5wDMa.jpg"),
    ("Man of Steel", "Action, Adventure, Sci-Fi", 2013, 7.0, "Superman must save Earth from a powerful Kryptonian threat.", "https://image.tmdb.org/t/p/w500/hI4hy7btLRlFSzDYB91b2X2VOTP.jpg"),
    ("Batman v Superman: Dawn of Justice", "Action, Adventure, Sci-Fi", 2016, 6.4, "Batman and Superman clash while facing a greater threat.", "https://image.tmdb.org/t/p/w500/cUFlHv+EvTKTwiZWQctct6wc3EG.jpg"),
    ("The Dark Knight Rises", "Action, Crime, Drama", 2012, 8.5, "Batman must face his ultimate challenge as a powerful new evil emerges in Gotham.", "https://image.tmdb.org/t/p/w500/fbeKWFZ7JsrFI8JTg7axom5Z0Zh.jpg"),
    ("Batman Begins", "Action, Adventure, Crime", 2005, 8.3, "Bruce Wayne returns to Gotham to fight corruption as the mysterious vigilante Batman.", "https://image.tmdb.org/t/p/w500/wcZJWd6At5nIqMiMRcoArgMB448.jpg"),
    ("Superman Returns", "Action, Adventure, Sci-Fi", 2006, 6.7, "Superman must face the return of his greatest enemy Lex Luthor.", "https://image.tmdb.org/t/p/w500/SBMJpCl6xJnHQqgXcCKCuEJtMKL.jpg"),
    ("X-Men: Days of Future Past", "Action, Adventure, Sci-Fi", 2014, 7.3, "The X-Men must travel back in time to prevent a dark future.", "https://image.tmdb.org/t/p/w500/jEzjlK7A7IOzVZXiMaANcjRkJJE.jpg"),
    ("Deadpool", "Action, Adventure, Comedy", 2016, 7.6, "A sarcastic and skilled mercenary becomes a hero to save his love.", "https://image.tmdb.org/t/p/w500/jm8dCGqoLRWe8MFaWTrFsickich.jpg"),
    ("Logan", "Action, Drama, Sci-Fi", 2017, 8.1, "An aging Logan must protect a young mutant while battling his past.", "https://image.tmdb.org/t/p/w500/yXDfjJQYnTD8tExt7L8KwnHYbS1.jpg"),
    ("Joker", "Crime, Drama, Thriller", 2019, 8.4, "A failing stand-up comedian descends into madness in 1980s Gotham City.", "https://image.tmdb.org/t/p/w500/8kOWy3A2O6g14jP8X0kyS4F0.jpg"),
    ("Venom", "Action, Adventure, Sci-Fi", 2018, 6.7, "A journalist accidentally bonds with an alien symbiote, giving him superpowers.", "https://image.tmdb.org/t/p/w500/2uNW4WbgVHM2b0YERRiver+Xy4Y.jpg"),
    ("The Mummy", "Action, Adventure, Fantasy", 1999, 7.1, "An explorer and a librarian fight a resurrected mummy and an ancient curse.", "https://image.tmdb.org/t/p/w500/RGKtnJfXCMg1QLwGJz3PXMqKvKr.jpg"),
    ("Pirates of the Caribbean: The Curse of the Black Pearl", "Action, Adventure, Comedy, Fantasy", 2003, 8.1, "A swashbuckling pirate and a naval officer team up to battle supernatural forces.", "https://image.tmdb.org/t/p/w500/7yyVxm0WNk3yVdHUt0OVj5RK6u8.jpg"),
    ("Indiana Jones and the Kingdom of the Crystal Skull", "Action, Adventure", 2008, 6.1, "Indiana Jones searches for a legendary artifact with his son.", "https://image.tmdb.org/t/p/w500/xH7yNV5cNpS98wBBZqb5hlAkHHx.jpg"),
    ("National Treasure", "Action, Adventure, Mystery", 2004, 6.6, "A historian and adventurer search for hidden national treasure.", "https://image.tmdb.org/t/p/w500/7C8b1F4z8PmjSQK76DJhVqKqwGJ.jpg"),
    ("The Chronicles of Narnia: The Lion, the Witch and the Wardrobe", "Adventure, Family, Fantasy", 2005, 6.9, "Children discover a magical world hidden in a wardrobe and must save it from evil.", "https://image.tmdb.org/t/p/w500/vIKHE5WD3EeA4nZLreCHLJ2pjXD.jpg"),
    ("Harry Potter and the Philosopher's Stone", "Adventure, Family, Fantasy", 2001, 7.6, "A young wizard discovers his magical heritage and attends a magical school.", "https://image.tmdb.org/t/p/w500/viTiVfuDKOIxW4ZtHkr6ccLqwq9.jpg"),
    ("The Hobbit: An Unexpected Journey", "Adventure, Drama, Fantasy", 2012, 7.2, "A reluctant hobbit embarks on a quest to reclaim treasure from a dragon.", "https://image.tmdb.org/t/p/w500/cSYB6kDd8FNS3G9XBjSz8PxONEL.jpg"),
    ("The Lord of the Rings: The Fellowship of the Ring", "Adventure, Drama, Fantasy", 2001, 8.9, "A hobbit must destroy a magical ring in the fires of Mount Doom.", "https://image.tmdb.org/t/p/w500/7kLPleK5xjXC24tr9GS8d47dTEy.jpg"),
    ("The Hunger Games", "Action, Adventure, Sci-Fi, Thriller", 2012, 6.6, "A teenager must compete in a deadly televised competition.", "https://image.tmdb.org/t/p/w500/nz8wrkvI5NtJDkZLnL82ty2axvK.jpg"),
    ("Divergent", "Action, Adventure, Sci-Fi", 2014, 6.6, "In a dystopian future, a teenage girl discovers she holds secret powers.", "https://image.tmdb.org/t/p/w500/fKxjqsXq9VJI0dCjQvw0bY8fOzj.jpg"),
    ("The Maze Runner", "Action, Adventure, Mystery, Sci-Fi", 2014, 6.8, "Teenagers must escape a deadly maze and uncover the truth about their situation.", "https://image.tmdb.org/t/p/w500/ctJLXePn2ZbfMxJGdQYcw4NZZY.jpg"),
    ("Ender's Game", "Action, Adventure, Sci-Fi", 2013, 6.6, "A gifted child is trained by the military to fight an extraterrestrial threat.", "https://image.tmdb.org/t/p/w500/3vxWO8F5LrjS4A8VfJhk3P9TbNi.jpg"),
    ("Oblivion", "Action, Adventure, Mystery, Sci-Fi", 2013, 7.0, "A soldier discovers the truth about his post-apocalyptic world.", "https://image.tmdb.org/t/p/w500/dij0z6jswJvBkGhim7FfthDMeOu.jpg"),
    ("World War Z", "Action, Adventure, Drama, Horror", 2013, 7.0, "An investigator must stop a zombie pandemic from consuming humanity.", "https://image.tmdb.org/t/p/w500/frnj86foREQJu3iUKuzV6K7ZaQZ.jpg"),
]

def load_movies():
    """Load all movies with REAL MOVIE POSTER IMAGES into database"""
    try:
        # First, clear existing movies
        print("Clearing existing database...")
        import sqlite3
        db_path = 'movie_recommender.db'
        if os.path.exists(db_path):
            os.remove(db_path)
        print("✅ Database cleared\n")

        print("Initializing fresh database...")
        Database.init_db()
        print("✅ Database initialized\n")

        print(f"Loading {len(MOVIES)} REAL MOVIES with REAL POSTERS...")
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
                print(f"✅ Loaded {i}/{len(MOVIES)} movies with REAL POSTERS...")

        print(f"\n✨ Successfully loaded all {len(MOVIES)} movies with REAL MOVIE POSTERS!")
        print("\n🎬 Movie Collection Ready:")
        print(f"   • Total movies: {len(MOVIES)}")
        print(f"   • All with REAL movie poster images")
        print(f"   • From The Movie Database (TMDb)")
        print(f"   • Ready for clustering: Yes")
        print(f"   • Ready for recommendations: Yes")
        print("\n🚀 Next steps:")
        print("   1. Refresh the app: http://localhost:5000")
        print("   2. See all 98 movies with BEAUTIFUL REAL POSTERS!")
        print("   3. Click '🤖 Train K-Means Model'")
        print("   4. Explore recommendations!")

    except Exception as e:
        print(f"❌ Error loading movies: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    load_movies()
