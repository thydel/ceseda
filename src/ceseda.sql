-- Code ChatGPT
WITH RECURSIVE
  params(cid, jour) AS (
    VALUES ('LEGITEXT000006070158', date('now', 'localtime'))
  ),
  version AS (
    SELECT v.id, v.cid
    FROM textes_versions v JOIN params p USING (cid)
    WHERE coalesce(nullif(v.date_debut, ''), '0001-01-01') <= p.jour
      AND p.jour < coalesce(nullif(v.date_fin, ''), '9999-12-31')
  ),
  liens_valides AS (
    SELECT s.*
    FROM sommaires s JOIN params p USING (cid)
    WHERE coalesce(nullif(s.debut, ''), '0001-01-01') <= p.jour
      AND p.jour < coalesce(nullif(s.fin, ''), '9999-12-31')
  ),
  arbre(cid, element, chemin, ordre, visites) AS (
    SELECT s.cid, s.element, json_array(), printf('%010d', s.position),
           '/' || s.element || '/'
    FROM liens_valides s JOIN version v USING (cid)
    WHERE s._source = 'struct/' || v.id AND s.parent IS NULL
    UNION ALL
    SELECT s.cid, s.element, json_insert(a.chemin, '$[#]', t.titre_ta),
           a.ordre || '.' || printf('%010d', s.position),
           a.visites || s.element || '/'
    FROM arbre a
    JOIN sections t ON t.id = a.element AND t.cid = a.cid
    JOIN liens_valides s ON s.parent = t.id AND s.cid = a.cid
    WHERE s._source = 'section_ta_liens'
      AND instr(a.visites, '/' || s.element || '/') = 0
  )
SELECT r.ordre, a.id, a.num AS numero, r.chemin,
       a.etat, a.date_debut, a.date_fin, a.bloc_textuel AS html, a.nota
FROM arbre r
JOIN articles a ON a.id = r.element AND a.cid = r.cid
CROSS JOIN params p
WHERE coalesce(nullif(a.date_debut, ''), '0001-01-01') <= p.jour
  AND p.jour < coalesce(nullif(a.date_fin, ''), '9999-12-31')
ORDER BY r.ordre;
