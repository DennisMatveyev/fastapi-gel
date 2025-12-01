CREATE MIGRATION m1hs5vnq23tz5fzahsgssgpnqipzrq24qddyonkb3xt47oxdqwqewa
    ONTO m13322hsokj442ryxjgevhhgzyai4wb2gxc6s362axy5fdsbn6ctiq
{
  CREATE ABSTRACT TYPE default::Timestamped {
      CREATE REQUIRED PROPERTY created_at: std::datetime {
          SET default := (std::datetime_of_statement());
      };
      CREATE REQUIRED PROPERTY updated_at: std::datetime {
          SET default := (std::datetime_of_statement());
      };
  };
  ALTER TYPE default::Card EXTENDING default::Timestamped LAST;
  ALTER TYPE default::Deck EXTENDING default::Timestamped LAST;
};
