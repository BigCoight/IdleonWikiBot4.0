=(function() local now=math.floor(os.time()/604800); local out={}
for w=now-1, now+99 do local row={tostring(w)} for s=1,3 do local names={} for _,it in ipairs(p._getItem(w,s)) do names[#names+1]=(type(it)=="table") and it.name or it end row[#row+1]=table.concat(names,"/") end out[#out+1]=table.concat(row,"|") end
return table.concat(out,"\n") end)()
