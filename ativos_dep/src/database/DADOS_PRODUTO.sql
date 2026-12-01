SELECT distinct
    P.SEQPRODUTO,  
    P.DESCCOMPLETA,
    cc.categoria n1,
    ff.seqfamilia

FROM consinco.map_categoria cc


INNER JOIN consinco.map_famdivcateg ff
      ON cc.seqcategoria = ff.seqcategoria
      AND cc.nrodivisao = ff.nrodivisao
        
INNER JOIN CONSINCO.MAP_PRODUTO P
      ON FF.SEQFAMILIA = P.SEQFAMILIA
        
  
WHERE cc.statuscategor ='A' 
    AND ff.status = 'A'
    AND cc.tipcategoria= 'M'
    AND cc.categoria in('PERECIVEIS','MERCEARIA LIQUIDA', 'NAO ALIMENTOS', 'MERCEARIA SECA')
    AND cc.nivelhierarquia = 1
    AND P.SEQPRODUTO IN (placeholders)
    
