-- 10. Names of all directors who have directed a movie that got a rating of at least 9.0

SELECT name
FROM people,
     directors,
     movies,
     ratings
WHERE people.id = directors.person_id
    AND directors.movie_id = movies.id
    AND movies.id = ratings.movie_id
    AND ratings.rating > 8.0;
