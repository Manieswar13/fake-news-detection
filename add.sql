set serveroutput on;
declare 
       a number;
       b number;
       sum_ab number;
       sub number;
       multi number;
      division number;
       
       
begin 
       a:=&a;
       b:=&b;
       sum_ab:=a+b;
       sub:=a-b;
       multi:=a*b;
       division:=a/b;
       
       dbms_output.put_line('sum of a , b is ='||sum_ab);
       dbms_output.put_line('sub of a ,b is ='||sub);
       dbms_output.put_line('multiplication of a ,b is ='||multi);
       dbms_output.put_line('division of a ,b is ='||division);

       
      

       
END;
/