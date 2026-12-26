insert_article = """
INSERT INTO articles (title, content, category, createdAt, updatedAt)
VALUES (?, ?, ?, ?, ?)
"""

get_articles = """
SELECT id, title, content, category, createdAt, updatedAt
FROM articles
ORDER BY createdAt DESC
"""


get_article_by_id = """
SELECT id, title, content, category, createdAt, updatedAt
FROM articles
WHERE id = ?
"""

delete_article_by_id = """
DELETE FROM articles WHERE id = ?
"""


update_article_by_id = """
    UPDATE articles
    SET title = ?, content = ?, category = ?, updatedAt = ?
    WHERE id = ?
"""
