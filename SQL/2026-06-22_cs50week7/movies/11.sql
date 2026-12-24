-- 11. Titles of the five highest rated movies (in order) that Chadwick Boseman starred in, starting with the highest rated

SELECT title
FROM movies,
     stars,
     people,
     ratings
WHERE movies.id = stars.movie_id
    AND stars.person_id = people.id
    AND people.name = 'Chadwick Boseman'
    AND movies.id = ratings.movie_id
ORDER BY rating DESC
LIMIT 5;
