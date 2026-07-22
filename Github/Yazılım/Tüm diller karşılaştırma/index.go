package main
import ("fmt";"os";"strconv")
func main(){
if len(os.Args)<4{return};
s1,_:=strconv.ParseFloat(os.Args[1],64);s2,_:=strconv.ParseFloat(os.Args[2],64);isl:=os.Args[3]
if isl=="+"{fmt.Println(s1+s2)}else if isl=="-"{fmt.Println(s1-s2)}else if isl=="*"{fmt.Println(s1*s2)}else if isl=="/"{if s2!=0{fmt.Println(s1/s2)}else{fmt.Println("Hata")}} }