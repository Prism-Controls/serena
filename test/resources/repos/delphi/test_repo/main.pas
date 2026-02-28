unit Main;

interface

uses
  SysUtils, Helper;

type
  TUser = class
  private
    FName: string;
    FAge: Integer;
  public
    constructor Create(const AName: string; AAge: Integer);
    function GetInfo: string;
    procedure UpdateAge(NewAge: Integer);
    property Name: string read FName write FName;
    property Age: Integer read FAge write FAge;
  end;

  TUserManager = class
  private
    FUsers: array of TUser;
    FCount: Integer;
  public
    constructor Create;
    procedure AddUser(User: TUser);
    function GetUserCount: Integer;
    function FindUserByName(const AName: string): TUser;
  end;

const
  MaxUsers = 100;
  AppVersion = '1.0';

function CalculateSum(A, B: Integer): Integer;
procedure PrintMessage(const Msg: string);

implementation

{ TUser }

constructor TUser.Create(const AName: string; AAge: Integer);
begin
  inherited Create;
  FName := AName;
  FAge := AAge;
end;

function TUser.GetInfo: string;
begin
  Result := Format('Name: %s, Age: %d', [FName, FAge]);
end;

procedure TUser.UpdateAge(NewAge: Integer);
begin
  FAge := NewAge;
end;

{ TUserManager }

constructor TUserManager.Create;
begin
  inherited Create;
  FCount := 0;
  SetLength(FUsers, 0);
end;

procedure TUserManager.AddUser(User: TUser);
begin
  Inc(FCount);
  SetLength(FUsers, FCount);
  FUsers[FCount - 1] := User;
end;

function TUserManager.GetUserCount: Integer;
begin
  Result := FCount;
end;

function TUserManager.FindUserByName(const AName: string): TUser;
var
  i: Integer;
begin
  Result := nil;
  for i := 0 to FCount - 1 do
  begin
    if FUsers[i].Name = AName then
    begin
      Result := FUsers[i];
      Exit;
    end;
  end;
end;

{ Standalone functions }

function CalculateSum(A, B: Integer): Integer;
begin
  Result := A + B;
end;

procedure PrintMessage(const Msg: string);
begin
  WriteLn(Msg);
end;

end.
