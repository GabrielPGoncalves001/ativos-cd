WITH BASE_LUCIANO AS(
  SELECT DISTINCT
      me.nroempresa,   
      e1.seqproduto,
      p.desccompleta,
      g.statuscompra,
      MAX(CASE WHEN c.nivelhierarquia = 1 THEN c.categoria END) AS N1,
      MAX(CASE WHEN c.nivelhierarquia = 2 THEN c.categoria END) AS N2,
      MAX(CASE WHEN c.nivelhierarquia = 3 THEN c.categoria END) AS N3
      
  FROM (
      SELECT 
          w.seqproduto,
          SUM(CASE WHEN w.nroempresa BETWEEN 1 AND 204 
                       AND w.statuscompra = 'I' 
                   THEN 1 ELSE 0 END) AS cont_inativos,

          SUM(CASE WHEN w.nroempresa IN (991, 999) 
                       AND w.statuscompra = 'A' 
                   THEN 1 ELSE 0 END) AS cont_cd,

          SUM(CASE WHEN w.estqloja = 0 AND w.nroempresa NOT IN (991, 999) 
                   THEN 1 ELSE 0 END) AS cont_estq
      FROM CONSINCO.MRL_PRODUTOEMPRESA w
      WHERE w.nroempresa NOT IN (8,10,19,18,49,52,990,992,993,994,995,996,997,998)
      GROUP BY w.seqproduto
  ) e1

  JOIN consinco.map_produto p
        ON p.seqproduto = e1.seqproduto

  JOIN consinco.map_famdivcateg f
        ON p.seqfamilia = f.seqfamilia

  JOIN consinco.max_empresa me
        ON me.nrodivisao = f.nrodivisao 

  JOIN consinco.map_categoria c 
        ON f.seqcategoria = c.seqcategoria 
       AND f.nrodivisao = c.nrodivisao
   
  JOIN consinco.mrl_produtoempresa g
       ON me.nroempresa = g.nroempresa
       AND e1.seqproduto = g.seqproduto   
      
  WHERE 
      e1.cont_inativos = 40
      AND e1.cont_cd      > 0
      AND e1.cont_estq    = 40
      AND g.statuscompra = 'A'
      AND me.nroempresa IN (999, 991)     
      AND p.desccompleta NOT LIKE 'MTU%'
      AND EXISTS (
          SELECT 1
          FROM consinco.map_categoria cx
          JOIN consinco.map_famdivcateg fy
                ON fy.seqcategoria = cx.seqcategoria
               AND fy.nrodivisao = me.nrodivisao
          WHERE fy.seqfamilia = p.seqfamilia
                AND cx.nivelhierarquia = 1
                AND (
                      cx.categoria LIKE '%NAO ALIMENTOS%' OR
                      cx.categoria LIKE '%PERECIVEIS%' OR
                      cx.categoria LIKE '%MERCEARIA SECA%' OR
                      cx.categoria LIKE '%MERCEARIA LIQUIDA%'
                    )
                AND EXISTS (
                    SELECT 1
                    FROM consinco.map_categoria c2
                    JOIN consinco.map_famdivcateg f2
                          ON f2.seqcategoria = c2.seqcategoria
                         AND f2.nrodivisao = me.nrodivisao
                    WHERE f2.seqfamilia = p.seqfamilia
                      AND c2.nivelhierarquia = 2
                     AND (
                           UPPER(c2.categoria) NOT LIKE '%HORTIFRUTI%'
                         OR UPPER(c2.categoria) NOT LIKE '%PROTEINA ANIMAL%'
                          )
                )                  
      )

  GROUP BY
      e1.seqproduto,
      p.desccompleta,
      me.nroempresa,
      g.statuscompra

  ORDER BY 
      e1.seqproduto ASC)
      
SELECT
      SEQPRODUTO,
      NROEMPRESA,
      'I' AS STATUS,
      1 AS NROSEGMENTO
FROM BASE_LUCIANO
WHERE N1 <> 'PERECIVEIS'
        