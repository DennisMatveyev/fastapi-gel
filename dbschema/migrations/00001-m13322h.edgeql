CREATE MIGRATION m13322hsokj442ryxjgevhhgzyai4wb2gxc6s362axy5fdsbn6ctiq
    ONTO initial
{
  CREATE FUTURE no_linkful_computed_splats;
  CREATE TYPE default::Card {
      CREATE REQUIRED PROPERTY back: std::str;
      CREATE REQUIRED PROPERTY front: std::str;
      CREATE REQUIRED PROPERTY order: std::int64;
  };
  CREATE TYPE default::Deck {
      CREATE MULTI LINK cards: default::Card {
          ON TARGET DELETE ALLOW;
          CREATE CONSTRAINT std::exclusive;
      };
      CREATE PROPERTY description: std::str;
      CREATE REQUIRED PROPERTY name: std::str;
  };
};
