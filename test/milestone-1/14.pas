program Valid_Keywords2;
type
  TPoint = record
    x: integer;
    y: integer;
  end;
var
  p: TPoint;
  s: set of integer;
  v: integer;
begin
  s := [1, 2, 3];
  if 2 in s then v := 10 else v := 0;
  with p do begin
    x := 1; y := 2;
  end;
  case v of
    0: v := 5;
    10: v := 15;
  else
    v := 20;
  end;
end.
