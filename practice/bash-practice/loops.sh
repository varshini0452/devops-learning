: <<'COMMENT'
for names in Icecream Shinchan Teddy
#do 
#   echo " I like $names "
#done

COMMENT

count=1

while [ "$count" -le 5 ]
do 
   echo " $count"
   count=$((count + 1))
done

